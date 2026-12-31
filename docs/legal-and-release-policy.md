# Legal, licensing, and release policy

This document records project hygiene. It is not legal advice and does not guarantee that the project or its contributors are immune from claims.

## Current software licence

Aura currently uses the MIT License in the root `LICENSE` file. Keep the complete licence text in source distributions and binary/package distributions. Preserve copyright and permission notices in substantial copies.

The MIT licence is permissive and includes an "as is" warranty/liability disclaimer. It does not:
- Transfer ownership of contributors' copyrights to the project owner.
- Grant rights to third-party software, trademarks, datasets, models, fonts, or media.
- Guarantee freedom from patent, trademark, privacy, consumer-protection, export, or other legal claims.
- Replace contracts, privacy notices, security obligations, or applicable laws.

Before changing the licence, check every existing contribution and bundled dependency for compatibility. Do not advertise Aura as dual-licensed unless both licence grants and all necessary rights are in place.

## Contributions

Contributors should submit only work they created or are authorised to contribute. They must identify third-party code and assets, preserve notices, and verify licence compatibility. By submitting a contribution to this MIT-licensed repository, a contributor offers that contribution under the repository's MIT licence, subject to their rights and applicable law. Do not submit confidential, copied, leaked, or unlicensed material.

A future corporate or commercial distribution may need a formal contributor agreement and professional legal review. Do not invent a CLA or claim that the project owns all contributions.

## Third-party material

Maintain [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md). Track code, dependencies, fonts, icons, images, audio, video, datasets, model weights, and generated assets separately. Respect attribution, source disclosure, share-alike, non-commercial, and redistribution restrictions. A link in the integration catalogue is not a licence to bundle or use the linked product.

## Name and branding

Read [TRADEMARKS.md](../TRADEMARKS.md). The Aura name has not been legally cleared. Do not assume the name can be registered or used exclusively in every jurisdiction.

## Privacy and user data

Before shipping hosted services, accounts, telemetry, analytics, cloud sync, or user-generated content, define what data is collected, why it is collected, retention/deletion controls, processors, cross-border transfers, and a privacy contact. Publish an accurate privacy notice and terms before collecting user data. Do not add telemetry or upload source code by default.

## Security and product claims

Read [SECURITY.md](../SECURITY.md). Do not call the interpreter a sandbox or claim production readiness, safety, compatibility, performance, or security without evidence. Keep beta/experimental labels visible until release criteria are met.

## Release checklist

Before a public release:
- [ ] Confirm the release version and supported platforms.
- [ ] Verify the root MIT licence and include all required notices.
- [ ] Review all dependencies and transitive dependencies.
- [ ] Generate a Software Bill of Materials (SBOM).
- [ ] Audit third-party code, media, fonts, datasets, and model licences.
- [ ] Check package contents and source distributions include licences and docs.
- [ ] Run the full test matrix and publish the exact results.
- [ ] Run security scanning and review dependency advisories.
- [ ] Verify trademark/name clearance and product branding.
- [ ] Add a privacy notice and terms before collecting personal data or operating hosted services.
- [ ] Obtain legal review appropriate to the distribution and jurisdictions.
- [ ] Keep a rollback plan and a supported vulnerability-reporting path.

## No guarantee

No checklist or disclaimer guarantees that no one can sue or that a claim will fail. Licensing, contributor rights, product liability, privacy, trademarks, and consumer obligations depend on the facts and applicable law. Seek qualified legal advice before commercial release or accepting outside contributions at scale.
