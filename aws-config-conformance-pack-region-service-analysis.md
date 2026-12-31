# Can you actually deploy that AWS Config Conformance Pack where you want it ? If you deploy it, how much will work ?

Author: [Baden Hughes](https://www.linkedin.com/in/badenhughes)

Last updated: 2026-12-30

Credits: Data all comes from AWS public sources or services, plus some sibling services I've been building along the way at [awsctrlcatlens.com](https://awsctrlcatlens.com) and [confpackrulebase.com](https://confpackrulebase.com) - more on them later. The analysis and scoring is produced by [regsvcvalconfpack](https://github.com/badenh/regsvcvalconfpack); the raw outputs are checked into that repo under `examples/`. Code was hacked together with Claude. All thinking/writing is a human, not AI.

## Contents

- [Why this came up](#why-this-came-up)
- [What a Conformance Pack actually is, and why region matters](#what-a-conformance-pack-actually-is-and-why-region-matters)
- [What we measured](#what-we-measured)
- [The results in one picture](#the-results-in-one-picture)
- [Three things that jumped out](#three-things-that-stood-out)
- [What if there's no region in your country](#what-if-theres-no-region-in-your-country)
- [Where the blocks come from](#where-the-rule-blocks-come-from)
- [Caveats](#caveats)
- [Where this goes next](#where-this-goes-next)
- [Conclusion](#conclusion)

## Why this came up

AWS publishes a couple of dozen Config [Conformance Packs](https://docs.aws.amazon.com/config/latest/developerguide/conformance-packs.html) that map onto specific national or jurisdictional compliance frameworks. There's a few MAS packs for Singapore, a BNM pack for Malaysia, two RBI packs for India, an APRA pack and a pair of ACSC packs for Australia, an NZISM pair for New Zealand, Germany C5, UK NCSC, Spain CCN-ENS, Canada CCCS, four US ones (FFIEC, HIPAA, CISA, NERC-CIP), and so on.

The logical relationship between any one of these packs and "the AWS region you'd actually deploy it in" is usually obvious - you'd put the MAS pack in the Singapore region, the C5 pack in Frankfurt, the CCCS pack in Montreal. Why ? Because if you are regulated by the associated standard, then that same country is where you're most likely to be hosting workloads if there's a local AWS region. What's less obvious is whether that pairing actually works end-to-end. A pack is a hundred-plus Config rules, each rule points at an underlying AWS service, and AWS doesn't ship every service to every region on day one or enable every control in every region ever.

The question we wanted to answer, in a slightly more general form than any individual customer asked it, is: given the logical pairing between a jurisdictional conformance pack and its AWS region, do they actually work together, and where they don't, why.

We wrote a small Python CLI tool [`regsvcvalconfpack`](https://github.com/badenh/regsvcvalconfpack) to score each rule in a conformance pack as deployable, blocked, or something in between, pointed it at the collection of AWS-published jurisdictional packs in docs and on GitHub, and the following is what came out.

## What a Conformance Pack actually is, and why region matters

An AWS Config Conformance Pack is just a CloudFormation template whose resources are mostly `AWS::Config::ConfigRule` entries. Each rule names a `SourceIdentifier` that resolves to either an AWS-managed Config rule (something like `S3_BUCKET_PUBLIC_READ_PROHIBITED`) or a custom Lambda. The pack as a whole is what AWS pitches as "codified best practices for compliance framework X" - MAS, BNM, APRA, NIST, CIS, and you can see [the full list in the aws-samples repo](https://github.com/awslabs/aws-config-rules/tree/master/aws-config-conformance-packs).

The region part is where it gets interesting. AWS Config doesn't advertise a per-region managed-rule availability list in any convenient place. What AWS does publish, via the [AWS Control Catalog](https://docs.aws.amazon.com/controlcatalog/latest/userguide/what-is-controlcatalog.html) service, is a registry of controls - each with an ARN, an owner service, and a list of regions it's available in. A decent chunk of the Config managed rules show up in the Control Catalog as the `Implementation` of a control. So if you want to know whether a given Config managed rule can deploy in a given region, the Control Catalog is where you look for the consolidated answer if you don't want to hunt down every single piece of AWS service documentation and find the per-rule per-region wrinkles.

There are some Config managed rules that haven't made it into the Control Catalog - but you can get a partial read on them by looking at the rule's scope (what resource types it monitors) and asking whether the underlying service has any controls at all in the region. If the answer is "no controls for this service exist in this region," the service probably isn't there, and the rule won't work either. That's heuristic, not authoritative, but it's useful and accurate most of the time.

With those two layers the `regsvcvalconfpack` tool can score each rule in a pack as deployable, blocked, likely-deployable, likely-blocked, or unknown. And then it writes out a modified pack with the blocked ones wrapped in a CloudFormation condition that evaluates to false, so you can deploy the pack and only the supported rules are evaluated continuously. There's a bonus dimension to this given the [constraints on the number of Conformance Packs and rules in each](https://docs.aws.amazon.com/config/latest/developerguide/configlimits.html) - there's no point wasting limited quotas on rules that never fire.

## What we measured

We grabbed every AWS-published jurisdictional Conformance Pack available in the [AWS GitHub repo](https://github.com/awslabs/aws-config-rules/tree/master/aws-config-conformance-packs) - MAS, BNM, RBI, APRA, ACSC, NCSC, NZISM, Germany C5, Spain CCN-ENS, Canada CCCS, Korea K-ISMS, Cambodia NBC-TRMG, plus the four US ones (FFIEC, HIPAA, CISA, NERC-CIP). We paired each of them with their jurisdiction's home AWS region.

![Jurisdictional packs × AWS regions tested](./graphics/map-pack-region-pairs.svg)

Where a jurisdiction has more than one region (India, Australia, Canada) we ran tests in all regions within that jurisdiction. For the US, where there are four default regions (`us-east-1`, `us-east-2`, `us-west-1`, `us-west-2`), we ran each US pack against all four to get a complete picture. For Cambodia, where there is no AWS region at all, we ran the NBC-TRMG pack against the three nearest regions a Cambodian customer might realistically use: Singapore, Bangkok and Kuala Lumpur.

There were 41 pairs in total, all of them scored against one point-in-time snapshot of the Control Catalog, dated 2026-12-29 (more on this later).

## The results in one table

Below is a summary scoreboard, grouped by what matters most. "Clean" is the share of rules that came out either `DEPLOYABLE` (catalog match in region) or `LIKELY_DEPLOYABLE` (service is in region per the fallback).

| Jurisdiction | Region | Conformance Pack(s) Tested | % clean |
|---|---|---|---:|
| Singapore | `ap-southeast-1` (Singapore) | MAS-TRMG, MAS-Notice-655, ABS-CCIGv2 | 97-98% |
| India | `ap-south-1` (Mumbai) | RBI Master Direction, RBI Basic | 98% |
| Australia | `ap-southeast-2` (Sydney) | APRA CPG-234, ACSC Essential8, ACSC ISM 1&2 | 96-100% |
| UK | `eu-west-2` (London) | NCSC CAF, NCSC CloudSec | 98% |
| Germany | `eu-central-1` (Frankfurt) | Germany C5 | 98% |
| Canada | `ca-central-1` (Montreal) | CCCS Medium | 98% |
| South Korea | `ap-northeast-2` (Seoul) | KISMS (K-ISMS) | 97% |
| US | `us-east-1` (North Virginia), `us-east-2` (Ohio), `us-west-1` (Northern California), `us-west-2` (Oregon) | FFIEC, HIPAA, CISA, NERC-CIP | 97-99% |
| India | `ap-south-2` (Hyderabad) | RBI Master Direction, RBI Basic | 67% |
| Australia | `ap-southeast-4` (Melbourne) | APRA CPG-234 | 76% |
| Canada | `ca-west-1` (Calgary) | CCCS Medium | 58% |
| Spain | `eu-south-2` (Zaragoza) | CCN-ENS Low/Medium/High | 62-64% |
| New Zealand | `ap-southeast-6` (Auckland) | NZISM Foundation, Extension | 33-47% |
| Malaysia | `ap-southeast-5` (Kuala Lumpur) | BNM-RMiT | 55% |
| Cambodia (no in-country region) | `ap-southeast-1` (Singapore) / `ap-southeast-7` (Bankgkok) / `ap-southeast-5` (Kuala Lumpur) | NBC-TRMG | 97% / 72% / 56% |

![% of pack rules deployable in the paired AWS region (non-US packs)](./graphics/scoreboard-nonus.svg)

![% of pack rules deployable in the paired AWS region (US packs)](./graphics/scoreboard-us.svg)

The raw outputs are [in the repo](https://github.com/badenh/regsvcvalconfpack/tree/main/examples), including the breakdowns per rule.

## Three things that stood out

What we want to pull out of this results table are three main observations.

The first is the cleanest signal: **if your jurisdiction has an AWS default region (the regions that are enabled automatically on a new account, typically older and more fully featured), the AWS-published pack for your jurisdiction basically just works**. Singapore, Mumbai, Sydney, London, Frankfurt, Montreal, both US regions - all land in the 96-100% band. Whatever residual noise is left is in the 2-4% of rules that live outside the Control Catalog's coverage and that the `regsvcvalconfpack` fallback can't confidently place. That's not a problem; that's a data-source limitation we know about.

The second is the opposite signal, and the one the `regsvcvalconfpack` tool is actually useful for: **if the region is an AWS opt-in region (the typically newer ones that an account has to explicitly enable), you lose a big chunk of coverage regardless of which pack you throw at it**. Melbourne (`ap-southeast-4`, opt-in) drops the APRA pack by 22 points against Sydney. Hyderabad (`ap-south-2`, opt-in) drops both RBI packs by 31 points against Mumbai. Calgary (`ca-west-1`, opt-in) drops the CCCS pack by 40 points against Montreal. Auckland (`ap-southeast-6`, opt-in) bottoms out around 47% on NZISM Foundation, and the NZISM Extension - which is only a dozen rules to begin with - loses two-thirds of them. Spain doesn't have a default region at all (only `eu-south-2`, opt-in), and all three CCN-ENS levels sit in the low 60's. Malaysia is an interesting case. The native BNM-RMiT pack in `ap-southeast-5` (opt-in) comes in at 55% clean - the pack is well-targeted to the jurisdiction but the region hasn't commissioned enough services yet to fully execute it.

The third observation, which we didn't expect going in, took a bit of effort to engineer. We wanted to isolate whether the drop is a property of being an opt-in region specifically, or a property of being a newer region generally. The US has the convenient feature of having four default regions - `us-east-1`, `us-east-2`, `us-west-1`, `us-west-2` - all old, all large, all close to full-service. So we ran the four US national packs against all four US regions, giving sixteen pack-region pairings. Every one of them came back **bit-identical** - literally the same `DEPLOYABLE`/`BLOCKED`/`UNKNOWN` counts for FFIEC in `us-east-1` as in `us-west-2`, and so on for every other US pack. Four older default regions in the same jurisdiction see exactly the same rule set. So whatever the Melbourne/Hyderabad/Calgary/Auckland/Spain/Malaysia drop is, it's really about *newness* - and the opt-in/default distinction is a reasonable proxy for newness because every opt-in region is a newer region, but it's the newness (and service availability) that drives the Config-rule coverage gap, not the opt-in flag itself. The gap may close with time, as AWS adds services into regions.

## What if there's no AWS region in your country ?

NBC-TRMG, the [National Bank of Cambodia's Technology Risk Management Guidelines pack](https://docs.aws.amazon.com/config/latest/developerguide/operational-best-practices-for-nbc-trmg.html), is the only AWS-published national conformance pack whose jurisdiction has no AWS region at all. That makes it a useful edge case for the "regulated, but no in-country region" scenario, which more jurisdictions than you'd think actually fall into - most of ASEAN, most of Africa, Central and South America minus Brazil, most of Central Europe, and so on. The question in that case isn't "which region do you use" but "which of the nearest regions gives most or hurts least."

We ran NBC-TRMG against three plausible candidates a Cambodian customer might realistically consider: Singapore (`ap-southeast-1`, default, the ASEAN financial hub), Bangkok (`ap-southeast-7`, opt-in, geographically closest), and Kuala Lumpur (`ap-southeast-5`, opt-in, also nearby).

| Target | Status | NBC-TRMG % clean |
|---|---|---:|
| `ap-southeast-1` (Singapore) | default | **97%** |
| `ap-southeast-7` (Bangkok) | opt-in | **72%** |
| `ap-southeast-5` (Kuala Lumpur) | opt-in | **56%** |

Singapore is in the usual 96-100% default-region band - the Config rules in the Cambodian pack are not substantially different in service coverage from any other Asia-Pacific jurisdictional pack, so a default region in the region just works. That's the pragmatic deploy target.

What's more interesting is what happens if the customer picks an opt-in region on sovereignty, latency or data-location grounds instead. Bangkok and Kuala Lumpur are both opt-in, both have broadly similar control counts, and both are geographically closer to Cambodia than Singapore. But Bangkok scores 16 points higher than KL for the same pack - 72% vs 56%. So "pick the opt-in region closest to the regulator" does not give a consistent answer; the specific service rollout in each opt-in region matters, and the tool is the way to see which services are present where.

For a jurisdiction with no in-country region, the operational trade-off is sharp. The nearest *default* region (97%) gets you compliance-visibility parity with jurisdictions that do have their own default region. The nearest *opt-in* region may be closer to home but will likely quietly drop 30-45 points of coverage. Which is the right answer isn't a technical question - it's a sovereignty and risk-tolerance question - but the technical picture is the one input the customer usually doesn't have unless they have specialized AWS skills or a trusted partner with the same.

As a cross-check for the "default region + national pack = ~97%" pattern, we also ran the [Korea K-ISMS pack](https://docs.aws.amazon.com/config/latest/developerguide/operational-best-practices-for-k-isms.html) against its home region `ap-northeast-2` (Seoul): 97% clean. Consistent with every other default-region pairing in this study.

## Where the rule blocks come from

If you look at which specific Config rules got blocked across all the newer-region runs, the same few service families keep appearing.

The ones we saw most often across the 41 runs:

- **IAM** rules - things like `IAM_USER_MFA_ENABLED`, `MFA_ENABLED_FOR_IAM_CONSOLE_ACCESS`, `ROOT_ACCOUNT_MFA_ENABLED`. This is a Control Catalog scoping convention rather than a service availability problem. IAM is global, but Config rules reporting IAM state are cataloged only in the home region. The verdict is technically right ("not available in this region") but it can be misleading if you don't know the convention.
- **SageMaker** - the notebook isolation and KMS rules are cataloged only in regions where SageMaker has fully shipped.
- **OpenSearch and Elasticsearch** - VPC-only, encryption-at-rest, node-to-node, CloudWatch logging. Same story.
- **WAFv2** logging, **Security Hub** enablement, **DMS** replication public-access check, **EMR** master public-IP, **Beanstalk** enhanced health reporting. Classic services that are rolled out later.
- **Backup plan** rules (for RDS, DynamoDB, EBS). Backup is in most regions but the rules aren't always cataloged.
- **ELBv2 ACM certificate required** and **Redshift public access check** show up repeatedly.

So if you're designing a region-appropriate Conformance Pack from scratch, these are the service families to watch in particular. If the service isn't deployed in your target region yet, the rule won't do anything useful - and you're better off dropping it from the pack than deploying a rule that reports "not applicable" at compliance-review time.

## Caveats

A few things should be noted.

The Control Catalog snapshot used here is point-in-time. AWS adds regions occasionally and controls more often; the numbers quoted here are a 30 December 2026 view, and while we'll update it regularly in `regsvcvalconfpack`, our medium term observation is that the catalog content changes infrequently. If you're using the tool to make a design decision, rerun it against the latest snapshot before you commit - a verdict that was `BLOCKED` in a given region last quarter may be `DEPLOYABLE` this one, and the direction of travel is almost always toward broader coverage rather than narrower.

The Control Catalog covers about 1,300 of the roughly 1,700 Config managed rules. The rest fall through to the service-inference fallback, which gives "likely-deployable" or "likely-blocked" verdicts based on whether *any* control for the inferred service is in the region. That's a reasonable proxy but it's not the same as a direct catalog match. The JSON outputs from `regsvcvalconfpack` tag every verdict with its source, so you can filter if you need to.

Custom rules (where `Owner != AWS`, i.e. customer-authored Lambdas or policies) can't be scored at all - we don't know what they do or what they depend on. The tool returns `CUSTOM` and tells you to verify manually.

The IAM "blocked" issue is worth flagging again for anyone running this on their own packs. If you see a bunch of IAM rules come back blocked in a region that isn't IAM's home region, that's almost always the Control Catalog's home-region convention and not an actual problem.

## Where this goes next

There are a few possible directions.

One is just to *analyze more jurisdictions and more regions* - there's no shortage of regulators and regulations in the world. We covered the English-speaking and European regulatory packs because that's what AWS publishes, but there's a very large second tier of customer-made, partner-made and framework-owner-made conformance packs out there that would be interesting to score and compare patterns against the managed set.

Another is tying this back into conformance pack *development or generation*. Not every regulator has an AWS-published Conformance Pack; a lot of jurisdictions don't. If you're building a pack from a framework's OSCAL catalog/profile stack (or anything equivalent), it'd be useful to have region-awareness in the selection step itself rather than leaving the filtering to a validator after the fact. The post-build validator approach supported by `regsvconfpack` gets you a deployable artifact either way, but you waste a lot of rule quota up front if you're building packs with things that simply don't work and can be reliably detected in advance.

The third is the more interesting policy question that sits behind all of this: *how do customers choose* between (a) deploying an aspirational framework pack and accepting silent dead weight, (b) filtering to only what works today and accepting a shrinking coverage report, or (c) picking a different region. For most jurisdictions the answer is "none of (a) (b) or (c), we think AWS will fill it in over the next year or two." But for customers who need sovereignty and compliance today, the tradeoff is real. Having a tool that shows you the delta clearly is a prerequisite to having that conversation at all.

## Conclusion

Don't take this as a criticism of AWS Config Managed Conformance Packs or how they are created. As far as we are aware, Conformance Packs are produced by jurisdiction-focused AWS solution architects as a response to customer demand.

The core of this write up is the interplay between Config rules and region-control enablement which is complex when you are looking across and between regions and services, again motivated by what customers need to be implemented to deliver against digital or data sovereignty requirements, or thinking through the security, compliance and operational implications in a multi-jurisdiction and multi-region context.

[Look me up](https://www.linkedin.com/in/badenhughes) if you want to chat about these kinds of things  or [get in touch](https://connect.badenhughes.com)

Copyright © 2026 Baden Hughes
