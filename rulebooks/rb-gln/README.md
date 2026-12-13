# Attestation Rulebook for attestations of type GLN

Category: non-qualified EAA

* Author(s):
  * [Dominik Halbeisen, GS1 Switzerland](dominik.halbeisen@gs1.ch)
  * [Dr. Sebastian Schmittner, EECC](mailto:sebastian.schmittner@eecc.de)
  * [Christian Fries, EECC](mailto:christian.fries@eecc.de)
* Previous Authors
* Reviewer(s):
  * [Florin Coptil, Robert Bosch GmbH](florin.coptil@de.bosch.com)
  * [Dominic Hurni, SBB] (dominic.hurni@sbb.ch)

*
* Contact:
  * [Florin Coptil](mailto:florin.coptil@bosch.com)*

* Feedback:

---

| Version | Date | Description |
| --- | --- | --- |
| 1.1 | 2026-10-02 | Restructured onto the generic WE BUILD attestation rulebook template (11 chapters). No normative content removed. |

**Written against:** ARF version 3.0.0, WE BUILD template version 1.0 (generic)

**Feedback:** [GitHub issues](https://github.com/webuild-consortium/webuild-attestation-rulebooks-catalog/issues)

## Table of contents

- [1 Introduction](#1-introduction)
  * [1.1 Document scope and purpose](#11-document-scope-and-purpose)
  * [1.2 Document structure](#12-document-structure)
  * [1.3 Key words](#13-key-words)
  * [1.4 Terminology](#14-terminology)
- [2 Compliance](#2-compliance)
  * [2.1 Compliance statement](#21-compliance-statement)
  * [2.2 Regulatory basis](#22-regulatory-basis)
  * [2.3 Traceability](#23-traceability)
- [3 Attestation attributes](#3-attestation-attributes)
  * [3.1 Introduction](#31-introduction)
  * [3.2 Mandatory attributes](#32-mandatory-attributes)
  * [3.3 Optional attributes](#33-optional-attributes)
  * [3.4 Conditional attributes](#34-conditional-attributes)
- [4 Metadata](#4-metadata)
  * [4.1 Mandatory metadata](#41-mandatory-metadata)
  * [4.2 Optional metadata](#42-optional-metadata)
  * [4.3 Conditional metadata](#43-conditional-metadata)
  * [4.4 Code lists](#44-code-lists)
  * [4.5 Integrity rules](#45-integrity-rules)
- [5 Formats](#5-formats)
  * [5.1 SD-JWT VC-based encoding](#51-sd-jwt-vc-based-encoding)
  * [5.2 ISO/IEC 18013-5-compliant encoding](#52-isoiec-18013-5-compliant-encoding)
  * [5.3 W3C Verifiable Credentials Data Model-based encoding](#53-w3c-verifiable-credentials-data-model-based-encoding)
  * [5.4 Mapping of attestation attributes](#54-mapping-of-attestation-attributes)
- [6 Protocols](#6-protocols)
- [7 Issuance](#7-issuance)
  * [7.1 Binding](#71-binding)
  * [7.2 Issuance Policy](#72-issuance-policy)
  * [7.3 Lifecycle management](#73-lifecycle-management)
  * [7.4 Embedded disclosure policy](#74-embedded-disclosure-policy)
- [8 Revocation](#8-revocation)
- [9 Presentation](#9-presentation)
  * [9.1 Presentation Policy](#91-presentation-policy)
  * [9.2 Presentation modes](#92-presentation-modes)
  * [9.3 Transactional data](#93-transactional-data)
- [10 Trust Framework](#10-trust-framework)
  * [10.1 GS1 Trust Chain](#101-gs1-trust-chain)
  * [10.2 GS1 trust model](#102-gs1-trust-model)
- [11 References](#11-references)


## 1 Introduction

This document describes the productive GS1 Trust Eco System, in particular the trust chain leading to the Organization Data Credential. The Organization Data Credential serves as the electronic attribute attestation (EAA) of the companies GLN, legal name and further properties such as address, parent organization, etc. [see gs1:organization Data Model in the gs1 web vocabulary](https://ref.gs1.org/voc/Organization). Certificates further up in the credential chain, such as the GS1 Company Prefix (GCP) credential, may be used as an EAA covering the most important attributes, such as GLN and legal name only in case of the GCP credential. The normative definition of the credential chain and its verification constraints is given in [Section 4](#4-GS1-Trust-Chain).

The GS1 GLN attestation provides a verifiable, standardized representation of a legal entity's GS1-registered identity and organization data, based on a company's Global Company Prefix, thereby supporting supply chain transparency and supplier due diligence within KYS processes.

The main advantage of the GLN credential is to connect the well established GS1 eco system of item, location and company identifiers to the EUBW. Since the GS1 ecosystem is already using verifiable Credentials (VC) as trusted and verifiable electronic attribute attestations, the connection to the EUBW is straight forward, even in terms of the technology.

### 1.1 Document scope and purpose

Within the Know Your Supplier (KYS) process, the GS1 GLN Attestation supports supply chain integrity by:

- Enabling to verify the supplier's registration in a globally recognized and globally interoperable identification system.
- Enabling trusted location and organization data.
- Contributing to reduce fraud and counterfeit risks through validated identification.
- Providing documented evidence for regulatory and audit compliance.

Overall, integrating GS1 GLN attestation into the EUBW KYS process enhances transparency, data reliability, and, most importantly, connects an already existing well established ID system for supplier due diligence across global operations.

The GS1 GLN attestation typically validates:

- The legal entity name registered with GS1
- The Global Location Number GLN of an organization, based on the Global Company Prefix licensed by GS1 to the holder of the GLN
- The entity's address and country as registered with GS1
- Confirmation of active membership and authorization to issue GS1 identifiers

The last point is a major benefit of adding the GLN attestation to the EUBW. The GCP license credential, which **must** be present in the credential chain leading to the `OrganizationDataCredential` used as the GLN EAA (see [Section 4](#4-GS1-Trust-Chain)), authorizes the holder to issue GS1 Key Credentials. This means that the provenance of Global Trade Item Identification Numbers (GTINs) **can** be verified on the basis of the GLN EAA.

### 1.2 Document structure

This Rulebook follows the generic WE BUILD attestation rulebook template. Chapter 2
states how it complies with the ARF and the applicable Regulations. Chapters 3 and 4
define the attributes and metadata in an encoding-independent manner. Chapter 5 states
the formats in which this attestation is issued. Chapters 6 to 9 cover protocols,
issuance, revocation and presentation. Chapter 10 sets out the trust framework, and
chapter 11 lists references.

### 1.3 Key words

This document uses the capitalised key words 'SHALL', 'SHOULD' and 'MAY' as specified
in [RFC 2119], to indicate requirements, recommendations and options.

In addition, 'must' (non-capitalised) indicates an external constraint, a requirement
not mandated by this document but by an external document. The word 'can' indicates a
capability. Other words such as 'will', 'is' and 'are' are statements of fact.

### 1.4 Terminology

| Term | Description |
| --- | --- |
| Global Location Number (GLN) | A 13-digit GS1 identifier used to uniquely identify legal entities and physical locations within global supply chains. Issued by the legal entity with a matching GS1-issued Global Company Prefix |
| GS1 Company Prefix (GCP) | The licence issued by a GS1 MO to an legal entity (organization), forming the basis upon which GLNs and other GS1 identifiers are constructed. |
| GS1 Member Organization (GS1 MO) | A member organization of GS1 such as GS1 Germany, GS1 US, GS1 France, etc. |
| GS1 Global Office (GS1 GO, legal name: GS1 AISBL) | Overarching GS1 orchanization for the global coordination of all GS1 MOs |
| Electronic Attribute Attestation (EAA) |  |
| Relying Party | An entity that relies on the attestation data presented by a Wallet Instance to make trust decisions. Relying Party and "Verifier" are used to mean exactly the same when refering to a party/role. |
| Issuer | The entity responsible for creating and signing an attestation and ensuring mandatory attributes are present. |

## 2 Compliance

### 2.1 Compliance statement

This Rulebook complies with the applicable requirements of Topic 12, Attestation
Rulebooks, in Annex 2 of the Architecture and Reference Framework, version 3.0.0. It
uses the terminology of Annex 1 of the ARF.

This GLN Attestation Rulebook is designed for use within the European Business Wallet (EUBW) framework and WeBuild consortium attestation catalog. Key compliance considerations:

- **eIDAS 2 / EAA classification**, When issued by GS1 or an authorized MO, the attestation is classified as an Electronic Attestation of Attributes (`attestation_legal_category: EAA`) per Regulation (EU) 2024/1183 (Section 7.2.4).
- **Data minimization**, Selective disclosure (Section 3.2) and optional attributes (Section 2.3) support GDPR-aligned data minimization; issuers **SHOULD NOT** include attributes beyond those required for the KYS use case.
- **KYS scope**, This rulebook covers GS1 organization identity and registered address only. Broader KYS requirements (beneficial ownership, AML, financial verification) are addressed by separate rulebooks in the WeBuild catalog.
- **GS1 licensing terms**, Credential issuance and use remain subject to GS1 Member Organization licensing policies and the [GS1 Digital Licenses](https://gs1.github.io/GS1DigitalLicenses/) governance model.

### 2.2 Regulatory basis

This attestation is not a qualified electronic attestation of attributes. The data
described in Annex V points b, c and e of Regulation (EU) 2024/1183 is addressed as
required by EW-DM-12-018 and as recommended by EW-DM-12-020 and EW-DM-12-022. Where a
recommendation is not followed, the reason is stated below.

### 2.3 Traceability

Every applicable requirement mapped to the section that satisfies it. Requirements
marked not applicable carry a stated reason.

| Requirement | Legacy ID | Applies | Satisfied in section | Note |
| --- | --- | --- | --- | --- |
| EW-DM-12-001 | ARB_01a | yes | 5 | W3C VCDM permitted for this category; no encoding defined in this version |
| EW-DM-12-002 | ARB_01b | yes | 5 | SD-JWT VC following the HAIP profile |
| EW-DM-12-003 | ARB_02 | no |  | Proximity presentation is not in scope |
| EW-DM-12-005 | ARB_04 | no |  | No W3C VCDM encoding is defined in this version |
| EW-DM-12-006 | ARB_05 | yes | 5 | Unique vct for this attestation type |
| EW-DM-12-007 | ARB_06 | yes | 3 | Attributes defined independently of encoding |
| EW-DM-12-008 | ARB_06a | no |  | No mdoc encoding is defined in this version |
| EW-DM-12-009 | ARB_06b | yes | 5 | SD-JWT VC claim naming |
| EW-DM-12-010 | ARB_07 | yes | 3 | Attributes reused from the catalogued vocabulary where one exists |
| EW-DM-12-012 | ARB_09 | yes | 3, 4 | Mandatory, optional and conditional stated per attribute |
| EW-DM-12-013 | ARB_10 | no |  | No domestic namespace is defined |
| EW-DM-12-014 | ARB_11 | no |  | Annex V and VII point a apply to QEAA and PuB-EAA |
| EW-DM-12-015 | ARB_12 | yes | 4.1 | EAA indication for a non-qualified EAA |
| EW-DM-12-016 / EW-DM-12-017 / EW-DM-12-018 | ARB_13 / ARB_14 / ARB_15 | yes | 2.2, 4.1 | Point b, EW-DM-12-018 for the non-qualified case |
| EW-DM-12-019 / EW-DM-12-020 | ARB_16 / ARB_17 | yes | 2.2 | Point c, recommendation for non-qualified EAA |
| EW-DM-12-021 / EW-DM-12-022 | ARB_18 / ARB_19 | yes | 2.2, 4.2 | Point e, recommendation for non-qualified EAA |
| EW-DM-12-023 / EW-DM-12-024 | ARB_20 / ARB_21 | yes | 4.2, 10 | Trust anchor location and the trust framework |
| EW-DM-12-029 | ARB_25 | yes | 4.1 | Legal category attribute; see the note in section 4.1 |
| EW-DM-12-030 | ARB_26 | yes | 10 | Trust anchor publication for non-qualified EAA |
| EW-DM-12-031 | ARB_27 | no |  | This attestation does not require the Relying Party to verify a PID |
| EW-DM-12-032 | ARB_28 | no |  | cryptographically_bound_to is not used by this attestation |
| EW-DM-12-034 | ARB_30 | yes | 5 | Selective disclosure stated per claim |
| EW-DM-12-035 | ARB_31 | no |  | No Claim Selective Disclosure Metadata document is used |
| EW-DM-12-038 | ARB_34 | yes | 7.1 | Device binding |

## 3 Attestation attributes

Attributes are defined here in an encoding-independent manner (EW-DM-12-007). The
encoding of each attribute is given in chapter 5.

### 3.1 Introduction

The GLN Number Attestation is designed to provide a verifiable, standardized representation of
a legal entity's GS1-registered identity and organization data, supporting supply chain transparency and
supplier due diligence within KYS processes.

This attestation type **SHOULD** be classified as **"EAA"** when issued based on the GS1 trust eco system, i.e. when a complete credential chain certifies this. The normative definition of a valid chain and its verification constraints are given in [Section 4](#4-GS1-Trust-Chain).

#### 3.1.1 Data Model

The GLN EAA is a [GS1 Organization Data Credential, as described in https://gs1.github.io/GS1DigitalLicenses section 7.3.2](https://gs1.github.io/GS1DigitalLicenses/#organization-data-credential).

The attributes below are based on the [GS1 Web Vocabulary](https://ref.gs1.org/voc/). Terms use the `gs1:` prefix (namespace `https://ref.gs1.org/voc/`). JSON-LD paths for the WeBuild KYS address extension are specified in Section 5.3.3.

##### Data types

Attribute **Type** values in the tables below use standard RDF / JSON-LD datatype IRIs. JSON-LD uses the `xsd:` prefix for [XML Schema Definition (XSD)](https://www.w3.org/TR/xmlschema11-2/) datatypes (namespace `http://www.w3.org/2001/XMLSchema#`), not `xs:`.

| **Type** | **Description** |
| --- | --- |
| `rdf:langString` | A language-tagged string. Properties of this type are **localized**: each value **MUST** carry a BCP 47 language tag. Multiple language variants **MAY** be provided. |
| `xsd:string` | A plain lexical string without a language tag. |
| `xsd:anyURI` | A URI or IRI. |

**Example, localized `rdf:langString` property:**

```json
"gs1:organizationLegalName": {
"@value": "EECC GmbH",
"@language": "de"
}
```

Multiple localized values **MAY** be expressed as an array of such objects.


### 3.2 Mandatory attributes

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| gs1 | [gs1](https://w3id.org/ebwv#gs1) | Information about the gs1 information | Object; the semantic reference points to the class "EconomicOperator" |
| address | [registeredAddress](https://w3id.org/ebwv#registeredAddress) | Information about the address | Object |

The GLN EAA **must** contain a `credentialSubject["gs1:organization"]` which **must** contain the following attributes:

| **Attribute** | **Definition** | **Type** |
| --- | --- | --- |
| `gs1:organizationName` | The entity name registered with GS1 (localized) | `rdf:langString` |
| `gs1:partyGLN` | The 13 digit main party GLN of the company | `xsd:string` |

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| organizationLegalName | [legalName](https://w3id.org/ebwv#legalName) | The legal entity name registered with GS1 | Rdf:langString |
| licenceKey | [licenceKey](https://w3id.org/ebwv#licenceKey) (property of a new "Licence" class) OR [GS1CompanyPrefix](https://w3id.org/ebwv#GS1CompanyPrefix) | The GS1 Company Prefix assigned to the organization | xsd:integer |
| GlobalLocationNumber | [identifier](https://w3id.org/ebwv#identifier) | The GLN (Global Location Number) | xsd:String |

| **Attribute** | **Definition** | **Type** |
| --- | --- | --- |
| `credentialSubject.id` | Digital Link URI representation of the GLN | `xsd:anyURI` |

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| postal_code | [postCode](https://w3id.org/ebwv#postCode) | The postal code of the city where the legal owner currently is registered or operates | String |
| locality | [postName](https://w3id.org/ebwv#postName) | The city where the legal owner currently is registered or operates | String |
| region | [adminUnitL2](https://w3id.org/ebwv#adminUnitL2) | The region where the legal owner currently is registered or operates | String |
| country | [adminUnitL1](https://w3id.org/ebwv#adminUnitL1) | The country where the legal owner currently is registered or operates | ISO 3166-1 alpha-2 |

Additionally, the GLN EAA's `credentialSubject["gs1:organization"]` **MUST** contain

| **Attribute** | **Definition** | **Type** |
| --- | --- | --- |
| `gs1:organizationLegalName` | The legal entity name registered with GS1 (localized) | `rdf:langString` |

#### 3.2.1 Address

The GLN EAA of type `OrganizationDataCredential` **MUST** contain a `credentialSubject["gs1:organization"]["gs1:address"]` which is a `gs1:PostalAddress` per the [GS1 Web Vocabulary PostalAddress](https://ref.gs1.org/voc/PostalAddress) data model. The country code of the address **MUST** be present. Depending on the country, all other attributes needed to make a valid postal address in that country **SHOULD** be present.

For a typical European postal addresses, `gs1:streetAddress` **SHOULD** be used for the primary address line. Additional address detail **MAY** be expressed in `gs1:streetAddressLine2` through `gs1:streetAddressLine4`. For post-office-box addresses, `gs1:postOfficeBoxNumber` **SHOULD** be used instead of street address lines.

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| issuance_date | [cred:validFrom](https://www.w3.org/2018/credentials/#validFrom) | The date and time when the attestation was issued (ISO 8601) | DateTime |
| expiry_date | [cred:validUntil](https://www.w3.org/2018/credentials/#validUntil) | The date and time when the attestation expires (ISO 8601) | DateTime |
| issuing_entity | [cred:issuer](https://www.w3.org/2018/credentials/#issuer) | The identifier of the legal entity that issued the attestation (typically the subject entity itself for self-issued attestations, or the QTSP identifier for QEAA) | String |
| attestation_legal_category | [attestationLegalCategory](https://w3id.org/ebwv#attestationLegalCategory) | Indicates the legal category of this attestation ("EAA" or "pubEAA"/"QEAA") | String |
| vct |  | A unique identifier (URL or URN) for the credential type, indicating which claims must be present and which can be selectively disclosed | String |

| **Attribute** | **Definition** | **Type** |
| --- | --- | --- |
| `gs1:streetAddress` | The primary street address line as free-form text (e.g. street name and house number, or building name). **SHOULD** be used before populating additional street lines. (localized) | `rdf:langString` |
| `gs1:streetAddressLine2` | The second street address line as free-form text (e.g. building, unit, or c/o information). (localized) | `rdf:langString` |
| `gs1:streetAddressLine3` | The third street address line as free-form text. (localized) | `rdf:langString` |
| `gs1:streetAddressLine4` | The fourth street address line as free-form text. (localized) | `rdf:langString` |
| `gs1:postOfficeBoxNumber` | The number identifying a post-office box; **SHOULD** be used instead of street address lines for PO box addresses. | `xsd:string` |
| `gs1:postalName` | The postal recipient name; **MAY** differ from `gs1:organizationName`. (localized) | `rdf:langString` |
| `gs1:postalCode` | The postal code where the legal entity is registered or operates | `xsd:string` |
| `gs1:addressLocality` | The locality (e.g. city) where the legal entity is registered or operates. (localized) | `rdf:langString` |
| `gs1:addressRegion` | The province or state (e.g. in abbreviated form) where the legal entity is registered or operates. (localized) | `rdf:langString` |
| `gs1:addressSuburb` | A suburb within a town or city. (localized) | `rdf:langString` |
| `gs1:countryCode` | ISO 3166-1 alpha-2 country code (nested in `gs1:addressCountry` → `gs1:Country`) | `xsd:string` |

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| trust_anchor_url | cred:? | URL where the trust anchor for verifying this attestation can be retrieved | URI |
| schema_version | cred:? | Version of the schema used | String |


#### 3.2.2 GS1 Trust Chain Link

The `OrganizationDataCredential` **must** link into the GS1 credential chain as specified in [Section 4](#4-GS1-Trust-Chain):

- When a GLN `KeyCredential` is present in the chain, `credentialSubject.keyAuthorization` (**SHOULD** be present) **must** be a resolvable URL referencing that `KeyCredential`.
- When no GLN `KeyCredential` is present, the `OrganizationDataCredential` **must** reference the matching `GS1CompanyPrefixLicenseCredential` directly (via `credentialSubject.keyAuthorization` or an equivalent resolvable chain link), in the same way a `KeyCredential` references its parent GCP credential via `extendsCredential`.

See [Section 4](#4-GS1-Trust-Chain) for the full set of chain composition and linkage constraints.

### 3.3 Optional attributes


### 3.4 Conditional attributes


## 4 Metadata

Metadata describes the attestation rather than its subject.

### 4.1 Mandatory metadata

The GLN EAA is a [GS1 Organization Data Credential](https://gs1.github.io/GS1DigitalLicenses/#organization-data-credential), which is a subtype of `DataCredential`. GS1 Data Credentials use the [W3C Verifiable Credentials Data Model Version 2.0](https://www.w3.org/TR/vc-data-model-2.0/) ([vc-data-model-2.0]). The VCDM credential format uses JSON-LD to encapsulate the details in a format that is well understood worldwide. A few optional properties of the W3C VCDM are mandatory in GS1 Data Credentials. These are outlined in [GS1 Data Credential Details (Section 7.2)](https://gs1.github.io/GS1DigitalLicenses/#data-credential-details).

#### 4.1.1 GS1 Data Credential VCDM core properties

| **Property** | **Requirement** |
| --- | --- |
| `@context` | In addition to the W3C VCDM 2.0 context, the GS1 Data Credential context **MUST** be included. For `OrganizationDataCredential`, this is the [organization context](https://ref.gs1.org/gs1/vc/organization-context) (see Section 5.3.1). |
| `id` | This property is optional in the VCDM but **MUST** be present in all GS1 Data Credentials. |
| `type` | This property **MUST** contain `VerifiableCredential` and **MUST** also contain `DataCredential`. For the GLN EAA, the type array **MUST** additionally include `OrganizationDataCredential` (see Section 5.3.1). |
| `issuer.id` | This property **MUST** be a Decentralized Identifier (DID) as defined in [did-1.1]. |
| `credentialSubject.id` | This property is optional in the VCDM but **MUST** be present and **MUST** be a [GS1 Digital Link URI](https://www.gs1.org/standards/Digital-Link/) as defined in [gs1-digital-link] (see Section 2.2.1). |
| `credentialStatus` | This property is optional in the VCDM but **MAY** be present. If present, this property **MUST** be of the type `BitstringStatusListEntry` defined in [vc-bitstring-status-list]. |
| `credentialSchema` | This property is optional in the VCDM but **MUST** be present in all GS1 Data Credentials and **MUST** be of the type `JsonSchema` defined in [vc-json-schema]. |
| `validFrom` | This property is optional in the VCDM but **MUST** be present in all GS1 Data Credentials. |
| `renderMethod` | This property is optional in the VCDM but **SHOULD** be present and **SHOULD** be of the type `TemplateRenderMethod` in [vc-render-method]. |

#### 4.1.2 WeBuild / EUBW additional mandatory metadata

When the GLN EAA is encoded as SD-JWT VC (Section 3.2), the following additional top-level claims are mandatory:

| **Data Identifier** | **Definition** | **Type** |
| --- | --- | --- |
| `attestation_legal_category` | Indicates the legal category of this attestation (`EAA` or `QEAA`) | `xsd:string` |
| `vct` | A unique identifier (URL or URN) for the credential type, indicating which claims **must** be present and which **can** be selectively disclosed | `xsd:anyURI` |

Encoding-independent metadata identifiers used elsewhere in this rulebook map to the GS1 VCDM properties above as follows: `issuance_date` → `validFrom`; `expiry_date` → `validUntil` (**SHOULD** be set); `issuing_entity` → `issuer.id`. See Section 3.4 for the full mapping.

**Legal category.** This Rulebook retains the `attestation_legal_category` attribute.
Section 4.1 of the generic template replaces it with the `category` attribute of
[ETSI TS 119 472-1], whose value for this category is `eaa:eu:non-qualified`.
EW-DM-12-029, legacy ARB_25, of ARF version 3.0.0 is a SHALL that still requires
`attestation_legal_category`, so the template and the ARF disagree. The attribute is
left as written and the deviation is recorded for the rulebook quality assurance group.

### 4.2 Optional metadata

| **Data Identifier** | **Definition** | **Type** |
| --- | --- | --- |
| `trust_anchor_url` | URL where the trust anchor for verifying this attestation **can** be retrieved | `xsd:anyURI` |
| `schema_version` | Version of the schema used | `xsd:string` |
| `description` | A human readable description of the content and purpouse of this credential/attestation | `xsd:string` |

### 4.3 Conditional metadata


### 4.4 Code lists

#### 4.4.1 Country Codes

For a complete list, refer to the ISO 3166-1 alpha-2 standard. Some Examples:

| **Code** | **Country** |
| --- | --- |
| DE | Germany |
| CH | Switzerland |
| FR | France |
| IT | Italy |
| ES | Spain |
| ... | ... |

### 4.5 Integrity rules

The following integrity rules **MUST** be enforced:

- `organizationName` **must not** be empty and contain at least one non-empty localized string.
- `organizationLegalName` **MUST NOT** be empty and contain at least one non-empty localized string.
- `partyGLN` **must** be the 13 digit GLN string.
- `postal_code` **MUST** be a non-empty string.
- `locality` **MUST** be a non-empty string.
- `region` **MUST** be a non-empty string.
- `country` **MUST** be a valid ISO 3166-1 alpha-2 country code.
- Each attribute identifier **MUST** appear at most once within its respective object scope.
- `partyGLN` **MUST** match the `{GLN}` assigned in the matching `GS1CompanyPrefixLicenseCredential` in the credential chain.
- When a GLN `KeyCredential` is present in the chain, `partyGLN` **MUST** also be verifiable against that credential (see [Section 4](#4-GS1-Trust-Chain)).

For the detailed constraints of credential-chain verification, see [Section 4](#4-GS1-Trust-Chain).


## 5 Formats


### 5.1 SD-JWT VC-based encoding

The GLN EAA **MAY** be encoded in the SD-JWT VC format to allow for selective disclosure of attestation attributes.

However, the only actual use case for selective disclosure that is foreseen at the time of writing would be to present the GLN while not disclosing the address, in which case the holder might as well present just the GLN `KeyCredential` from the credential chain or even just the `GS1CompanyPrefixLicenseCredential` rather than presenting the `OrganizationDataCredential`. Either credential **must** still be validated as part of the complete chain defined in [Section 4](#4-GS1-Trust-Chain). This would serve exactly the same purpose without the technical complexity of hash obfuscation/disclosure.


The SD-JWT payload for the GLN EAA **MUST** embed a [W3C Verifiable Credentials Data Model 2.0](https://www.w3.org/TR/vc-data-model-2.0/) (VCDM) credential structure as defined in [RFC 9901] Appendix A.4.
The top-level VCDM properties (`@context`, `type`, `issuer`, `credentialSubject`, `credentialSchema`, and related metadata) are carried directly in the JWT claims set. Selectively disclosable claims within `credentialSubject` are represented as `_sd` digests at issuance time per [RFC 9901]. Holder binding (only applicable to the license credentials in the credential chain; see Section 4) **MUST** use a `cnf` claim at the top level of the SD-JWT payload. The WeBuild-specific `vct` and `attestation_legal_category` claims are additional top-level JWT claims REQUIRED by the SD-JWT VC profile. Revocation status for SD-JWT verification **MUST** use the SD-JWT VC `status` claim (see Section 3.2.2).

The embedded VCDM payload of the GLN EAA **SHOULD** use the GS1 `OrganizationDataCredential` type (see Section 2), although the `KeyCredential` or `GS1CompanyPrefixLicenseCredential` which **must** be present in the credential chain of the `OrganizationDataCredential` (Section 4) may be presented instead when the GS1 registered address is not to be disclosed.

**Selective Disclosure:** When using the `OrganizationDataCredential` data model, the `gs1:address` porperty **MAY** be selectively disclosable, enabling a legal entity to disclose only the attributes requested by a Relying Party.


**Verifiable Credential Type (`vct`):** `vct: eu.we-build:gln:1`


> :warning: **TBD:** Also assign vcts to `KeyCredential`, etc.?
> Could be `"vct": "https://gs1.org/voc/OrganizationDataCredential"`

#### 5.1.1 Attribute Encoding Table


All claims listed in Section 2 above **MUST** be present in plain text in the JWT payload and **MUST NOT** be hash-obfuscated, unless explicitly listed below.

**Claims that MAY be hash-obfuscated** (`_sd` digests per [RFC 9901]):

- `credentialSubject.organization.gs1:address`
  - the entire object, including all nested address properties
- `renderMethod`
  - the entire object, including all nested properties

**Notes:**

- Attribute paths use dot notation for nested JWT claims; GS1 vocabulary terms retain their `gs1:` prefix as JSON property names (compact JSON-LD form).
- Issuers **SHOULD** include `https://ref.gs1.org/voc/` in `@context` when emitting address and legal-name properties (Section 5.3.3).
- `iat`, `exp`, and `iss` follow RFC 7519; `validFrom`, `validUntil`, and `issuer` follow VCDM 2.0. Issuers **SHOULD** keep JWT and VCDM temporal and issuer values consistent.

#### 5.1.2 Status Claim

For SD-JWT VC-compliant GLN EAA, revocation status **MUST** be expressed and
validated using the SD-JWT VC `status` claim. When the attestation technical validity period is
greater than 24 hours, the `status` claim **MUST** be present.

The embedded W3C VCDM payload **MAY** additionally carry a `credentialStatus` property
(`BitstringStatusListEntry`) for structural parity with GS1 Digital Licenses (Section 8.1), but it the issuer **SHULD** rather just include the status list in one place matching the chosen serialization format. If the status list is represented twice it **MUST** be the exact same status list.
Relying Parties verifying an SD-JWT VC presentation **MUST** validate revocation only via the
`status` claim and **MUST NOT** treat `credentialStatus` as authoritative in the SD-JWT path,
even when both are present.

The `status` claim **MUST** be a JSON object with the following members:

- `type` (string): **MUST** be `"status-list"`.
- `status_list_credential` (string, URI): The URI of the Status List Credential document that
  contains the status bitstring.
- `status_list_index` (integer, >= 0): The zero-based index into the status list bitstring that
  corresponds to this credential.
- `status_purpose` (string): **MUST** be `"revocation"` for this attestation.

When present in the embedded VCDM payload, `credentialStatus` **SHOULD** describe the same
status list entry as the `status` claim (equivalent `statusListCredential` /
`status_list_credential` and index values).

**Examples:**

**SD-JWT VC `status` claim**

Defined in https://www.ietf.org/archive/id/draft-ietf-oauth-status-list-21.html

The SD-JWT definition of status lists omits purpose. Therefor the purpose `revocation` is assumed for GS1 specific credentials.

```json
"status": {
"status_list": {
"idx": 67609,
"uri": "https://company-wallet-dev.prod-k8s.eecc.de/api/registry/status/revocation/20c50bdb-40f0-4466-bcc9-1ce695900dad"
}
}
```


**W3C Data Model 2.0 `credentialStatus` claim**

Defined in https://www.w3.org/TR/vc-bitstring-status-list

```json
"credentialStatus": {
"id": "https://company-wallet-dev.prod-k8s.eecc.de/api/registry/status/revocation/20c50bdb-40f0-4466-bcc9-1ce695900dad#67609",
"type": "BitstringStatusListEntry",
"statusPurpose": "revocation",
"statusListIndex": "67609",
"statusListCredential": "https://company-wallet-dev.prod-k8s.eecc.de/api/registry/status/revocation/20c50bdb-40f0-4466-bcc9-1ce695900dad"
}
```

#### 5.1.3 Example Payload

The following is a non-normative example of a GLN Number SD-JWT VC payload embedding a W3C
VCDM 2.0 `OrganizationDataCredential` per [RFC 9901] Appendix A.4. The example shows the
pre-issuance JWT claims set; at issuance, selectively disclosable claims within
`credentialSubject` are replaced by `_sd` digests and corresponding Disclosures are appended to
the SD-JWT compact serialization.

```json
{
  "vct": "eu.we-build:gln:1",
  "attestation_legal_category": "EAA",
  "iss": "did:web:company-wallet-dev.prod-k8s.eecc.de:api:registry:did:eecc",
  "iat": 1710000000,
  "exp": 1741536000,
  "sub": "did:web:company-wallet-dev.prod-k8s.eecc.de:api:registry:did:eecc",
  "@context": [
    "https://www.w3.org/ns/credentials/v2",
    "https://ref.gs1.org/gs1/vc/organization-context",
    "https://ref.gs1.org/voc/"
  ],
  "type": [
    "VerifiableCredential",
    "OrganizationDataCredential"
  ],
  "id": "https://company-wallet-dev.prod-k8s.eecc.de/api/registry/vc/organization-data/4047111000006",
  "issuer": {
    "id": "did:web:company-wallet-dev.prod-k8s.eecc.de:api:registry:did:eecc",
    "name": "EECC"
  },
  "validFrom": "2024-03-09T12:00:00Z",
  "validUntil": "2025-03-09T12:00:00Z",
  "name": "GS1 Organization Data Credential",
  "description": "Carries organization facts for a commissioned GLN, including legal name and registered address. Extends the GS1 Digital License trust chain via the paired GLN KeyCredential referenced in keyAuthorization.",
  "credentialSubject": {
    "id": "https://id.gs1.org/417/4047111000006",
    "keyAuthorization": "https://company-wallet-dev.prod-k8s.eecc.de/api/registry/vc/key/4047111000006",
    "organization": {
      "@type": "gs1:Organization",
      "gs1:partyGLN": "4047111000006",
      "gs1:organizationName": "EECC",
      "gs1:organizationLegalName": "EECC GmbH",
      "gs1:address": {
        "@type": "gs1:PostalAddress",
        "gs1:postalCode": "10115",
        "gs1:addressLocality": "Berlin",
        "gs1:addressRegion": "Berlin",
        "gs1:addressCountry": {
          "@type": "gs1:Country",
          "gs1:countryCode": "DE"
        }
      }
    }
  },
  "status": {
    "status_list": {
      "idx": 67609,
      "uri": "https://company-wallet-dev.prod-k8s.eecc.de/api/registry/status/revocation/20c50bdb-40f0-4466-bcc9-1ce695900dad"
    }
  },
  "credentialSchema": {
    "id": "https://id.gs1.org/vc/schema/v1/organizationdata",
    "type": "JsonSchema"
  },
  "renderMethod": [
    {
      "template": {
        "id": "https://gs1.github.io/GS1DigitalLicenses/templates/gs1-sample-license-template.svg",
        "mediaType": "image/svg+xml"
      },
      "renderSuite": "svg-mustache",
      "name": "SVG for web display",
      "type": "TemplateRenderMethod"
    }
  ],
  "trust_anchor_url": "https://trust.webuildconsortium.eu/anchors/gs1/eidas-tl",
  "schema_version": "0.1.0",
  "cnf": {
    "jwk": {
      "kty": "EC",
      "crv": "P-256",
      "x": "abc-123_def-456_ghi-789_jkl-012",
      "y": "mno-345_pqr-678_stu-901_vwx-234"
    }
  }
}
```

For examples of the credentials in the credential chain (Section 4), see Section 5.3.5 below.


> :warning: TBD: Should we also include an SD-JWT representation of the other credentials in the chain?
> Proposition: Apply the same the same W3C DM wrapper to have a generic solution

### 5.2 ISO/IEC 18013-5-compliant encoding

ISO/IEC 18013-5 (also called mdoc) is out of scope for this Rulebook, as offline proximity
presentation is not a current requirement for the GLN Number attestation.

### 5.3 W3C Verifiable Credentials Data Model-based encoding

The GLN EAA **MAY** be encoded using the [W3C Verifiable Credentials Data Model 2.0](https://www.w3.org/TR/vc-data-model-2.0/) (VCDM). It is an `OrganizationDataCredential` as defined in the [GS1 Digital Licenses](https://gs1.github.io/GS1DigitalLicenses/) specification.

GLN verification in the GS1 ecosystem relies on a credential chain whose composition and validation constraints are defined normatively in [Section 4](#4-GS1-Trust-Chain). At minimum, the chain comprises an `OrganizationDataCredential`, a matching `GS1CompanyPrefixLicenseCredential` (GCP credential), and a matching `GS1PrefixLicenseCredential` (Prefix credential); it **may** additionally include a matching GLN `KeyCredential`. The credential types involved are:

| Credential type | Role in the chain |
| --- | --- |
| `GS1PrefixLicenseCredential` | Root license issued by GS1 Global Office (GO) to a Member Organization (MO); **mandatory** in every chain (Section 4). |
| `GS1CompanyPrefixLicenseCredential` | Company prefix license issued by an MO; carries the mandatory party GLN in `credentialSubject.organization.gs1:partyGLN`; **mandatory** in every chain (Section 4). |
| `KeyCredential` | Asserts that a specific GLN has been commissioned; **optional** but **must** be validated when present; extends from the GCP credential via `extendsCredential` (Section 4). |
| `OrganizationDataCredential` | Carries organization facts (legal name, party GLN, address); the GLN EAA; see [Organization Data Credential Examples](https://gs1.github.io/GS1DigitalLicenses/#sample-organization-data-credential). |

Encoding-specific VCDM requirements for each credential type are given in Sections 5.3.1–3.3.3; GS1-specific `extendsCredential` resolution rules are in Section 5.3.4.


> :warning: TBD: What are the WeBuild Credential format requirements?
> Needs to be determined by Florin and Dominik


European Business Wallet presentations in the WeBuild KYS workflow **MAY** use SD-JWT VC (Section 3.2) or W3C VCDM depending on wallet and verifier capability. SD-JWT VC encoding (Section 3.2) embeds the same GS1 VCDM 2.0 payload structure as JSON-LD or JWT-secured credentials (Section 3.3), following [RFC 9901] Appendix A.4; selective disclosure applies to claims within `credentialSubject` while VCDM envelope properties remain always visible.

#### 5.3.1 JSON-LD contexts and credential types

| Credential type | `@context` entries (minimum) | Defined in |
| --- | --- | --- |
| `GS1CompanyPrefixLicenseCredential` | `https://www.w3.org/ns/credentials/v2`, `https://ref.gs1.org/gs1/vc/license-context` | [license-context](https://ref.gs1.org/gs1/vc/license-context) |
| `KeyCredential` | `https://www.w3.org/ns/credentials/v2`, `https://ref.gs1.org/gs1/vc/declaration-context` | [declaration-context](https://ref.gs1.org/gs1/vc/declaration-context) |
| `OrganizationDataCredential` | above + `https://ref.gs1.org/gs1/vc/organization-context` | [organization-context](https://ref.gs1.org/gs1/vc/organization-context) |

The `type` array **MUST** include `VerifiableCredential` and the respective GS1 type. License credentials in the backing chain use `https://ref.gs1.org/gs1/vc/license-context`, see Section 5.1.3. The company prefix license **must** includes `credentialSubject.organization.gs1:partyGLN` (the main party GLN only).

#### 5.3.2 KeyCredential (GLN identity)

A GLN `KeyCredential` asserts that the licensee has commissioned a specific GLN. The party GLN **MAY**
alternatively be verified via the parent `GS1CompanyPrefixLicenseCredential` (Section 5.3.4).
Normative requirements from [ID Key Credential Details](https://gs1.github.io/GS1DigitalLicenses/#key-credentials-details):

| **VCDM property** | **Requirement** |
| --- | --- |
| `credentialSubject.id` | **MUST** be a [GS1 Digital Link URI](https://www.gs1.org/standards/Digital-Link/) for the GLN (primary key **K**, no key qualifiers) |
| `extendsCredential` | **Mandatory**, **MUST** reference the parent GS1 Company Prefix Credential per Section 5.3.4 |
| `issuer.id` | **MUST** be a DID |
| `validFrom` | **MUST** be present |
| `name` | **MUST** be present (**SHOULD** be `"GS1 ID Key Credential"`) |
| `description` | **MUST** be present |
| `credentialStatus` | **MUST** be present; type `BitstringStatusListEntry` |
| `credentialSchema` | **MUST** be present; type `JsonSchema` (e.g. `https://id.gs1.org/vc/schema/v1/key`) |
| `id` | **MUST** be present; **SHOULD** be a globally unique resolvable URL |
| `renderMethod` | **SHOULD** be present; type `TemplateRenderMethod` |

The GLN is encoded in `credentialSubject.id` as a GS1 Digital Link URI with application identifier **417** (e.g. `https://id.gs1.org/417/{GLN}`), not as a separate claim property. See the [GLN Key Credential example](https://gs1.github.io/GS1DigitalLicenses/#gln-key-credential) in GS1 Digital Licenses.

#### 5.3.3 OrganizationDataCredential (organization data)

The GLN EAA is a `OrganizationDataCredential` which is a `DataCredential` subtype that carries organization facts for the GLN identified in `credentialSubject.id`. Normative requirements from [Organization Data Credential](https://gs1.github.io/GS1DigitalLicenses/#organization-data-credential) and [GS1 Data Credential Details](https://gs1.github.io/GS1DigitalLicenses/#data-credential-details):

| **Property** | **Requirement** |
| --- | --- |
| `id` | **MUST** be present |
| `credentialSubject.id` | **MUST** be the same GLN GS1 Digital Link URI as the corresponding `KeyCredential` |
| `organization` | **Mandatory**, **MUST** contain `gs1:partyGLN` and `gs1:organizationName` (see [Organization Data JSON Schema](https://id.gs1.org/vc/schema/v1/organizationdata)) |
| `keyAuthorization` | **SHOULD** reference the GLN `KeyCredential` when present; if no `KeyCredential` is in the chain, **MUST** reference the matching `GS1CompanyPrefixLicenseCredential` directly (Section 4) |
| `validFrom` | **MUST** be present (DataCredential base requirement) |
| `credentialStatus` | **MAY** be present; if present, **MUST** be `BitstringStatusListEntry` |
| `credentialSchema` | **MUST** be present; type `JsonSchema` |
| `renderMethod` | **SHOULD** be present (DataCredential base requirement) |

See Section 2 for the detailed data model.


**Note:** In the GS1 Web Vocabulary, `gs1:address` is an optional object property of `gs1:Organization` (typed `gs1:PostalAddress`). The normative GS1 `OrganizationDataCredential` schema does not require it; this rulebook makes address attributes mandatory for the WeBuild KYS attestation. The value under `gs1:address` reflects the organization's address as recorded in GS1 membership data. It **MAY** therefore differ from the statutory registered address held by national commercial registers (e.g. the German Handelsregister) or from addresses attested by other authentic sources in European Business Wallet (EUBW) KYS flows (e.g. EUCC). Relying Parties assembling multi-credential wallet presentations **SHOULD** treat each address as source-specific and **MUST NOT** assume equivalence across attestations without explicit cross-checking.

Issuers **SHOULD** include `https://ref.gs1.org/voc/` (or an equivalent GS1 vocabulary context) in `@context` alongside `organization-context` when emitting extended organization properties. MO policy **MAY** restrict which optional vocabulary terms (e.g. `gs1:streetAddress`) may not or must be included.


#### 5.3.4 Link to GS1 license chain (`extendsCredential`)

The `extendsCredential` property on license credentials and GLN `KeyCredential`s is **Mandatory** per [GS1 Digital Licenses](https://gs1.github.io/GS1DigitalLicenses/). Chain composition and the required references between credentials are defined normatively in [Section 4](#4-GS1-Trust-Chain). This section specifies additional GS1-specific resolution rules for `extendsCredential` that complement Section 4.

Verifiers **MUST** apply these rules when resolving the chain:

**Party GLN vs. additional GLNs:** Each `GS1CompanyPrefixLicenseCredential` carries exactly one
mandatory party GLN in `credentialSubject.organization.gs1:partyGLN`, the main legal-entity
GLN assigned with the company prefix. It does **not** list other location GLNs under that
prefix.

- When the attested GLN equals the party GLN on a valid `GS1CompanyPrefixLicenseCredential`,
  verifiers **MAY** accept either that license credential (reading `organization.gs1:partyGLN`) **or**
  a GLN `KeyCredential` for the same GLN as sufficient evidence of GLN assignment.
- When the attested GLN is **not** the party GLN, verifiers **MUST** require a valid GLN
  `KeyCredential` whose `credentialSubject.id` Digital Link URI identifies that GLN.

**`extendsCredential` chain rules:**
- If `credentialSubject.id` contains a GS1 Digital Link with primary key **K** and **no key qualifiers**, then `extendsCredential` **MUST** reference a GS1 License Credential whose `licenseValue` is the prefix string that **K** starts with (typically the `GS1CompanyPrefixLicenseCredential` for the company prefix).
- If `credentialSubject.id` contains primary key **K** **with key qualifiers**, then `extendsCredential` **MUST** reference a `KeyCredential` whose `credentialSubject.id` contains the same primary key **K** without qualifiers.

Verifiers **MUST** additionally validate the full license chain back to a GS1 Global Office root credential (`GS1PrefixLicenseCredential`), including signature verification and revocation status at each hop, see [Validating GS1 ID Key Credentials](https://gs1.github.io/GS1DigitalLicenses/validating_keys.html), [Validating GS1 License Credentials](https://gs1.github.io/GS1DigitalLicenses/license_validation.html), and [Section 4](#4-GS1-Trust-Chain). A reference implementation of GS1 chain validation is available at https://github.com/european-epc-competence-center/vc-verifier-rules

For a GLN `KeyCredential` **K** with subject Digital Link **D** and parent credential **P** (at `extendsCredential`), verifiers **MUST** also apply ([validating_keys.html](https://gs1.github.io/GS1DigitalLicenses/validating_keys.html)):

- **K** **MUST** be valid VCDM 2.0 with a valid issuer DID signature; **K** `validFrom` **MUST NOT** be in the future.
- If **D** has primary key **PK** without key qualifiers: **P** **MUST** be a valid GS1 License Credential; `issuer(K)` **MUST** match `credentialSubject(P)`; **PK** **MUST** begin with `licenseValue` from **P**.
- If **D** has key qualifiers: **P** **MUST** be a valid GS1 ID Key Credential; `issuer(K)` **MUST** match `issuer(P)`; primary key of **P**'s subject **MUST** equal **PK**.

The `OrganizationDataCredential` links into the chain via `keyAuthorization` as specified in [Section 4](#4-GS1-Trust-Chain) (referencing either the GLN `KeyCredential` or, when absent, the `GS1CompanyPrefixLicenseCredential` directly).

#### 5.3.5 Examples

Normative GS1 examples (JWT and decoded JSON-LD) are published in [GS1 Digital Licenses](https://gs1.github.io/GS1DigitalLicenses/):

- GLN KeyCredential: [gln-key-credential](https://gs1.github.io/GS1DigitalLicenses/#gln-key-credential)
- Organization data (minimal schema): [sample-organization-data-credential](https://gs1.github.io/GS1DigitalLicenses/#sample-organization-data-credential)

License examples (Company Prefix, Prefix) are in [License Examples](https://gs1.github.io/GS1DigitalLicenses/#License-Examples).

The following non-normative example extends `OrganizationDataCredential` with WeBuild KYS mandatory address and legal-name attributes via GS1 Web Vocabulary:

```json
{
  "@context": [
    "https://www.w3.org/ns/credentials/v2",
    "https://ref.gs1.org/gs1/vc/organization-context",
    "https://ref.gs1.org/voc/"
  ],
  "type": ["VerifiableCredential", "OrganizationDataCredential"],
  "id": "https://example.gs1.org/vc/organization-data/0810159550000",
  "issuer": {
    "id": "did:web:example.gs1.org",
    "name": "GS1 Example MO"
  },
  "validFrom": "2026-01-15T10:00:00Z",
  "credentialSubject": {
    "id": "https://id.gs1.org/417/0810159550000",
    "keyAuthorization": "https://example.gs1.org/vc/key/0810159550000",
    "organization": {
      "@type": "gs1:Organization",
      "gs1:partyGLN": "0810159550000",
      "gs1:organizationName": "Healthy Tots",
      "gs1:organizationLegalName": "Healthy Tots GmbH",
      "gs1:address": {
        "@type": "gs1:PostalAddress",
        "gs1:postalCode": "10115",
        "gs1:addressLocality": "Berlin",
        "gs1:addressRegion": "Berlin",
        "gs1:addressCountry": {
          "@type": "gs1:Country",
          "gs1:countryCode": "DE"
        }
      }
    }
  },
  "credentialStatus": {
    "type": "BitstringStatusListEntry",
    "statusPurpose": "revocation",
    "statusListIndex": "42",
    "statusListCredential": "https://example.gs1.org/status/revocation/1"
  },
  "credentialSchema": {
    "id": "https://id.gs1.org/vc/schema/v1/organizationdata",
    "type": "JsonSchema"
  }
}
```

The following non-normative example shows the parent `GS1CompanyPrefixLicenseCredential`
from the credential chain (Section 4) in JSON-LD form with an embedded `DataIntegrityProof`. A Member
Organization issues this credential to authorize a company to use a GS1 Company Prefix.
`credentialSubject.organization.gs1:partyGLN` is **mandatory** and identifies the company's
main **party GLN**, the primary legal-entity GLN assigned with the prefix license. The
company prefix license carries **only** this party GLN, not additional location GLNs.

GLN `KeyCredential`s for other GLNs commissioned under the same prefix **MUST** extend from
this company prefix license (or from another `KeyCredential` per Section 5.3.4) via
`extendsCredential`. For the **party GLN** itself, verifiers **MAY** establish GLN validity from
either the `GS1CompanyPrefixLicenseCredential` (via `organization.gs1:partyGLN`) or a GLN
`KeyCredential` whose `credentialSubject.id` Digital Link URI identifies the same GLN. For
**any other GLN** under the company prefix, a valid GLN `KeyCredential` **MUST** be present in the chain (Section 4).

The credential uses the same W3C VCDM 2.0 property envelope as GLN credentials (`@context`,
`type`, `credentialSubject`, `credentialStatus`, `credentialSchema`, `renderMethod`, `name`,
`description`). An SD-JWT encoding would carry the identical VCDM claims set (excluding `proof`)
in the JWT payload per [RFC 9901] Appendix A.4.

```json
{
  "type": [
    "VerifiableCredential",
    "GS1CompanyPrefixLicenseCredential"
  ],
  "proof": {
    "type": "DataIntegrityProof",
    "created": "2026-06-29T13:00:01Z",
    "verificationMethod": "did:web:company-wallet-dev.prod-k8s.eecc.de:api:registry:did:gs1_germany#companyPrefix",
    "proofPurpose": "assertionMethod",
    "proofValue": "z4PSocSkkzFfMfkzzQWRAgZ1Xk47dtpRWY9Wq48sEjk435W9pK3kDLTrx2M6uVfQDW683XQx8wgEKeZambefVNMMb",
    "cryptosuite": "ecdsa-rdfc-2019"
  },
  "issuer": {
    "id": "did:web:company-wallet-dev.prod-k8s.eecc.de:api:registry:did:gs1_germany",
    "name": "GS1 Germany"
  },
  /**
   *
   * This is the important bit defined by the data model
   *
   */
  "credentialSubject": {
    "id": "did:web:company-wallet-dev.prod-k8s.eecc.de:api:registry:did:eecc",
    "extendsCredential": "https://company-wallet-dev.prod-k8s.eecc.de/api/registry/vc/license/gs1_prefix/406",
    "licenseValue": "04065544",
    "alternativeLicenseValue": "4065544",
    "organization": {
      "gs1:partyGLN": "4047111000006",
      "gs1:organizationName": "EECC"
    }
  },
  "id": "https://company-wallet-dev.prod-k8s.eecc.de/api/registry/vc/license/gs1_prefix/4065544",
  "validFrom": "2026-06-29T12:58:17Z",
  "credentialStatus": {
    "id": "https://company-wallet-dev.prod-k8s.eecc.de/api/registry/status/revocation/20c50bdb-40f0-4466-bcc9-1ce695900dad#67609",
    "type": "BitstringStatusListEntry",
    "statusPurpose": "revocation",
    "statusListIndex": "67609",
    "statusListCredential": "https://company-wallet-dev.prod-k8s.eecc.de/api/registry/status/revocation/20c50bdb-40f0-4466-bcc9-1ce695900dad"
  },
  "credentialSchema": {
    "id": "https://id.gs1.org/vc/schema/v1/companyprefix",
    "type": "JsonSchema"
  },
  "@context": [
    "https://www.w3.org/ns/credentials/v2",
    "https://ref.gs1.org/gs1/vc/license-context",
    "https://raw.githubusercontent.com/european-epc-competence-center/jsonld-context/refs/heads/main/context/render-method"
  ],
  "renderMethod": [
    {
      "template": {
        "id": "https://gs1.github.io/GS1DigitalLicenses/templates/gs1-sample-license-template.svg",
        "mediaType": "image/svg+xml"
      },
      "renderSuite": "svg-mustache",
      "name": "SVG for web display",
      "type": "TemplateRenderMethod"
    }
  ],
  "name": "GS1 Company Prefix License",
  "description": "Authorizes a member company to use a specific GS1 Company Prefix for creating globally unique product identifiers. Issued by a Member Organization to companies within their region, this credential extends from a GS1 Prefix License and enables the company to generate GTINs, GLNs, and other GS1 identification keys for their products, locations, and business entities. Essential for supply chain traceability and global commerce."
}
```

### 5.4 Mapping of attestation attributes

The following table summarizes where each attribute of the general data model (Section 2) is mapped in VCDM JSON-LD serialization (Section 3.3) and SD-JWT VC serialization (Section 3.2). Paths use dot notation; GS1 vocabulary terms retain their `gs1:` prefix as JSON property names (compact JSON-LD form). In SD-JWT VC, the embedded VCDM payload is carried as top-level JWT claims per [RFC 9901] Appendix A.4, paths below are therefore identical unless a separate JWT-native claim is listed.

| **Section 2 attribute** | **VCDM JSON-LD** | **SD-JWT VC** |
| --- | --- | --- |
| **Mandatory organization attributes** |  |  |
| `gs1:partyGLN` | `credentialSubject.organization.gs1:partyGLN` | `credentialSubject.organization.gs1:partyGLN` |
| `gs1:organizationName` | `credentialSubject.organization.gs1:organizationName` | `credentialSubject.organization.gs1:organizationName` |
| `gs1:organizationLegalName` | `credentialSubject.organization.gs1:organizationLegalName` | `credentialSubject.organization.gs1:organizationLegalName` |
| `credentialSubject.id` (GLN Digital Link URI) | `credentialSubject.id` (path **MUST** end in `/417/{gs1:partyGLN}`) | `credentialSubject.id` (path **MUST** end in `/417/{gs1:partyGLN}`) |
| `gs1:address` (`gs1:PostalAddress`) | `credentialSubject.organization.gs1:address` | `credentialSubject.organization.gs1:address` (MAY be selectively disclosable via `_sd`; Section 3.2.1) |
| `credentialSubject.keyAuthorization` | `credentialSubject.keyAuthorization` | `credentialSubject.keyAuthorization` |
| **Derived from credential chain (Section 4)** |  |  |
| Company Prefix (`licenceKey`) | Not stored on `OrganizationDataCredential`; derived by resolving the chain per Section 4 → `KeyCredential` (if present) → `extendsCredential` → `licenseValue` on the referenced `GS1CompanyPrefixLicenseCredential` | Same as VCDM JSON-LD |
| **Mandatory credential metadata** |  |  |
| `@context` | `@context` | `@context` |
| `id` | `id` | `id` |
| `type` | `type` (includes `VerifiableCredential`, `DataCredential`, `OrganizationDataCredential`) | `type` |
| `issuing_entity` | `issuer.id` (DID) | `issuer.id`; also JWT `iss` (RFC 7519; **SHOULD** match `issuer.id`) |
| `issuance_date` | `validFrom` (ISO 8601 date-time) | `validFrom`; also JWT `iat` (Unix timestamp; **SHOULD** be consistent with `validFrom`) |
| `expiry_date` | `validUntil` (ISO 8601 date-time; **SHOULD** be set) | `validUntil`; also JWT `exp` (Unix timestamp; **SHOULD** be consistent with `validUntil`) |
| `credentialSchema` | `credentialSchema` (`JsonSchema`) | `credentialSchema` |
| `credentialStatus` (revocation) | `credentialStatus` (`BitstringStatusListEntry`; Section 8.1) | `status` (authoritative for revocation; Section 3.2.2). `credentialStatus` **MAY** be present for structural parity but **MUST NOT** be used for revocation checks |
| `renderMethod` | `renderMethod` (`TemplateRenderMethod`) | `renderMethod` (MAY be selectively disclosable via `_sd`; Section 3.2.1) |
| **WeBuild / SD-JWT additional mandatory metadata** |  |  |
| `attestation_legal_category` | , (SD-JWT VC only) | `attestation_legal_category` |
| `vct` | , (SD-JWT VC only) | `vct` (`eu.we-build:gln:1`) |
| **Optional metadata** |  |  |
| `trust_anchor_url` | `trust_anchor_url` (top-level WeBuild extension; **MAY**) | `trust_anchor_url` |
| `schema_version` | `schema_version` (top-level WeBuild extension; **MAY**) | `schema_version` |
| `description` | `description` (**MAY**; GS1 Data Credential) | `description` |

**Notes:**

- `gs1:partyGLN` is also represented implicitly in `credentialSubject.id` as the GS1 Digital Link URI with application identifier **417**. When validating the credential chain (Section 4), verifiers **MAY** additionally read the party GLN from `GS1CompanyPrefixLicenseCredential` `credentialSubject.organization.gs1:partyGLN` (Section 5.3.4).
- SD-JWT VC embeds the same VCDM claim structure as JSON-LD; selectively disclosable claims within `credentialSubject` are replaced by `_sd` digests at issuance time (Section 3.2.1).
- Issuers **SHOULD** keep JWT-native claims (`iss`, `iat`, `exp`) and their VCDM counterparts (`issuer`, `validFrom`, `validUntil`) consistent (Section 3.2.1).

## 6 Protocols

This attestation is issued using OpenID for Verifiable Credential Issuance
[OpenID4VCI] and presented using OpenID for Verifiable Presentations [OpenID4VP], both
as profiled by [HAIP].

## 7 Issuance

### 7.1 Holder Key Binding at Issuance (Wallet Binding)

This is a fundamental security requirement that prevents credential theft and ensures an attestation is bound to a specific wallet.
**What it is:** Where the attestation is device-bound (see table below), the Holder's wallet **MUST** perform a "proof-of-possession" challenge to prove it controls a specific private key. The Attestation Provider then embeds the corresponding public key into the attestation payload before signing it.
**Why it matters:** This process creates a permanent, cryptographic link between the attestation and the Holder's wallet. During presentation (as described in Chapter 9), a Relying Party can then challenge the presenting wallet to prove it still controls that same private key. This verification step makes stolen or copied attestation files useless to a thief, as they will not have the required private key.

| Field | Value | Source |
| --- | --- | --- |
| Device-bound | MAY | EW-DM-12-038 |
| Cryptographically bound to | none | EW-DM-12-032 |
| Relying Party must also verify a PID | no | EW-DM-12-031 |
| Binding subject | legal person, the entity whose beneficial owners are attested | [AMLR 2024/1624] Article 62 |

Holder binding is expressed through the `cnf` claim recorded in section 4.1, where it
is used.

### 7.2 Issuance Policy

An Issuance Policy defines the minimum rules, policies, and procedures that any compliant Attestation Provider **SHALL** follow when issuing attestations of this type.
For transparency and to allow Relying Parties to programmatically assess their trust in the attestation, each Attestation Provider **SHALL** publish their terms and conditions, a generic Trust Services Policy, and an EAA Policy (per attestation type) in accordance with **[ETSI TS 119 471]**. These policies must be accepted by the Holder upon receipt of the attestation.
This section references key concepts from **[ETSI TS 119 471]** and **[ETSI TS 119 461]**. The most critical issuance concepts for a rulebook author to understand and specify are explained below:

#### **1. Core Issuer Obligations**

Any entity acting as an authorized Attestation Provider under this rulebook **SHALL** comply with the following general obligations:
**Issuance Basis and Timestamping:** The Provider **SHALL** issue the attestation based on information and supporting documentation that is valid and accurate at the exact moment of issuance. A timestamp of issuance (iat in SD-JWT VC) **MUST** be included in each attestation. This enables a Relying Party to not only verify the attestation's temporal validity but also to correctly validate the Attestation Provider's trust status as it was at the moment of issuance (e.g., by checking against a historical Trust List).
**Data Currency and Revocation:** The Provider is responsible for the ongoing accuracy of the attested information. The Provider **MUST** immediately revoke the attestation if any change occurs that affects the validity or accuracy of the underlying data.

#### **2. Identity and Attribute Proofing (as per ETSI TS 119 461)**

This refers to the rigor with which the Attestation Provider verifies the information before issuing the attestation. The level of trust a Relying Party can place in an attestation depends directly on the quality of this proofing process.
**Identity Proofing:** This is the process of verifying the identity of the subject. For example, for registered legal entities in a national register, this **MUST** involve verifying its active registration in the respective register.
**Attribute Proofing:** This is the process of verifying the specific claims (attributes) being attested. The Provider **MUST** verify the attributes against a designated authentic data source (as defined by the author below).

#### **3. Architectural Pattern for EAA Provider Trust**
To enable the EAA Provider to implement the basic verification steps described in Chapter 9, the following general issuer obligations apply to all EAA Providers:
* EAA Provider SHALL make the key it signs with verifiable through the trust framework of chapter 10.
* Issuer obligation differ for the different trust mechanisms

##### Attestation Chaining (Issuer Component with Access Certificate)
1.  **Provider Identity Credential:** The EAA Provider **MUST** possess an **Access Certificate** issued by a Qualified Trust Service Provider (QTSP). This certicate already contain a `signing_key` parameter holding the public key the Provider uses to sign the issued EAAs.
2.  **Trust Chaining Mechanism:** The EAA Provider **MUST** include their access certificate in the header of every EAA they issue. This allows a Relying Party to verify the EAA signature using the public key from the embedded access certificate and then verify the access certificate itself against the eIDAS Trusted List.

###### Attestation Chaining (EBW with EBWOID)
1.  **Provider Identity Credential:** The EAA Provider **MUST** possess their own European Business Wallet Owner Identity (EBWOID), issued by a Qualified Trust Service Provider (QTSP). To be authorized to sign and issue other EAAs, this EBWOID **MUST** contain a `signing_key` parameter holding the public key the Provider uses to sign the issued EAAs.
2.  **Trust Chaining Mechanism:** The EAA Provider **MUST** include their own EBWOID (or a reference/chain to it) in the header of every EAA they issue. This allows a Relying Party to verify the EAA signature using the public key from the embedded EBWOID, and then verify the EBWOID itself against the eIDAS Trusted List.

##### QSEAL
[to be described]

##### to be defined according to ADR#336
[to be described]

#### **4. Batch Issuance (Protocol Optimization)**
This is a technical efficiency and privacy feature defined in the underlying OpenID4VCI protocols.
**What it is:** A technical capability allowing a Wallet to request, and an Attestation Provider to issue, multiple credentials simultaneously in a single API interaction, rather than requiring separate network connections for each credential.
**Application to this Rulebook:** For unique, long-lived business attestations, batch issuance is typically **Optional** or **Not Applicable**, as these credentials do not require multi-copy anonymity and are issued on a one-off basis.

When issuing a GLN Attestation, the Issuer SHALL comply with the following obligations.


### 7.3 Lifecycle management

- The attestation is issued by the legal entity itself in the EAA case, or by a QTSP
  or authorised competent body in the QEAA case, as recorded in section 7.3.
- Revocation and suspension triggers are recorded in chapter 8.
- Where beneficial ownership changes, a superseding attestation is issued and the
  previous one revoked, as described in chapter 8.

### 7.4 Embedded disclosure policy

This attestation defines no embedded disclosure policy.

## 8 Revocation

An attestation SHALL remain valid only while its underlying information is accurate, complete, and legally effective.

**Revocation Mechanism**
- Token Status List: The issuer must maintain an active IETF Token Status List (aligned with the Attestation Status List mechanism specified by the EU Commission).
- Credential Metadata: The metadata status_list must be populated in every issued CompanyInfo attestation, referencing the status list URI and the credential's specific index.

## 9. Request, Presentation and Verification

FIXED
To verify and validate a received presentation of an attestation of this type,
the following steps SHALL be performed:

1.  **Cryptographic Integrity Verification (Tamper Proof):**
    The Verifier **MUST** verify that the received attestation data has not been altered or tampered with since its issuance. The wallet shall validate the digital signature over the attestation using a trusted public key (trust anchor) obtained according to the framework detailed in Chapter 10.
2.  **Issuer Authentication and Trust Evaluation:**
    The Verifier **MUST** verify the identity and regulatory standing of the Attestation Provider. The Verifier **MUST** verify that a trust anchor (Qualified Trust Service Provider (QTSP) for EAAs or the designated national Supervisory Body for other attestation), has confirmed that the attestation issuer owned the public key corresponding to the private key used to sign the verified attestation at the time of issuance.
3.  **Temporal Validity Verification:**
    The Verifier **MUST** verify that the attestation is within its stated validity window. An attestation that has not yet taken effect or has already expired **SHOULD** be accepted, regardless of any other successful checks.
4.  **Revocation Status Verification:**
    The Verifier **MUST** verify the real-time revocation status of the received attestation as described in Chapter 8, unless:
*   The attestation is explicitly defined as short-lived; or
*   The remaining lifetime of the attestation is below the designated revocation time threshold.
5.  **Holder Wallet and Device Binding Verification:**
    Where the attestation is device-bound according to section 7.1, the Verifier **MUST** verify the Holder's presentation signature and the presentation's binding to achieve two critical security checks:
*   Ensure that the presenter has not submitted a copied or replayed attestation
*   Validate that the presented attestation was issued to this exact presenting wallet instance.

*Primary use cases:*
- Bank KYC for Corporate Account Opening (per AMLR Articles 20-25)
- Supplier Onboarding (KYS with UBO Transparency)
- Regulatory Submission for company to Transparency Register  ( Proposed Implementing Act dated 26/11/2025)
- Regulatory Reporting for company (Transparency Register Cross-Reference)
- Ongoing Monitoring (AMLR Article 25)

### 9.1. Relying Party Role ( RP Instance - EUDI Wallet)

[AUTHOR] Add obligations specific to this attestation type below. Do not edit the
list above.

### 9.2. EBW Relying Party Role ( EBW Wallet - EBW Wallet)

Following the principle of mutual identification the verification in the **European Business Wallet (EBW)** ecosystem is designed as a mutual cryptographic process. Unlike traditional consumer wallet flows, EBW transactions must satisfy high-assurance, machine-to-machine (M2M) environments. Verification of EAAs is executed under two distinct conditions:

1.  **Relying Party Role:** When an EBW Owner receives a presented attestation from a Holder and must verify its cryptographic claims before providing a service or executing a transaction.
2.  **Holder Role:** When an EBW Holder receives an incoming Presentation Request and must verify the identity and system integrity of the requesting Relying Party before releasing confidential, non-public attestation data.

The system performs these verification steps to achieve three core business and regulatory objectives:
**Trust Augmentation:** Establishing the absolute cryptographic authenticity of exchanged data and validating the identity of the participating legal entities.
**Liability Allocation:** Fulfilling statutory due diligence to minimize operational risk and programmatically shift liability to the responsible party (Issuer or Holder).
**Data Protection:** Safeguarding highly confidential corporate data (e.g., ultimate beneficial ownership, control structures) stored in the EBW against unauthorized harvest or access.

#### 9.2.1 Relying Party obligation during request
1.  **Include own identification and authorization data in presentation requests:**
    When requesting non-public and therefore confidential data, the Relying Party **SHALL** include its own **EBWOID** and **BWUA** (using the `ebwoid` and `ebw_wallet_unit` format blocks in the `verifier_info` array of the Request Object) to allow the receiving Holder to:
*   Enforce automated consent and exchange policies based on the Verifier’s legal identity and verified platform integrity.
*   Ensure the request originates from a valid wallet instance rather than uncertified or spoofed software.
*   *Operational Constraint:* Requesters that do not present a valid EBWOID and BWUA **SHOULD NOT** receive confidential attestations.
2.  **Request Wallet Unit Attestations (BWUA):**
    The Relying Party **SHOULD** include a request for the Holder’s Business Wallet Unit Attestation (BWUA)  to mitigate the risk of interacting with a revoked, compromised, or modified wallet instance.
3.  **Adhere to Data Minimization (Purpose Limitation):**
    The Relying Party **SHALL** only request attributes that are strictly necessary to fulfill the stated business purpose of the transaction.
4.  **Respect Trust Model Registration:**
    Where the trust model for a requested attestation requires Relying Party registration, the RP **SHALL** only request attributes it is explicitly registered and authorized to request.

#### 9.2.2. Holder and Relying Party obligation during verification

To protect the Holder and Relying Party from processing fraudulent, tampered, or stolen attestations, they  **MUST** programmatically execute the following five verification steps on all received attestations. Holder and Relying Party performing the verification steps are called Verifier within the rest of this chapter. The Verifier can perform the steps only if the EBW supports the verification steps, therefore the EBW Wallet Provider **MUST** support the following verification steps with their EBW:

##### 9.2.2.1 Impact of Cryptographic Verification on Holder Liability
The mandatory validation of incoming requests protects the Holder when operating in high-security, backend-to-backend environments:

*   **Establishes Non-Repudiation (Defense Against Dispute):** By validating the signature of the Request Object against the public key attested inside the Relying Party's EBWOID, the Relying Party cannot later deny having initiated the transaction or requested the data. This protects the Holder from legal claims that they disclosed confidential business secrets without a valid, authorized request.
*   **Protects Against Impersonation (Defense Against Data Breaches):** It cryptographically proves the request did not originate from a malicious actor who simply spoofed the Relying Party's public `client_id` or metadata. Because the transaction requires a signature generated by the private key securely held within the Relying Party's hardware wallet, the Holder is guaranteed they are communicating with the actual legal entity identified in the EBWOID.
*   **Fulfills Statutory Due Diligence (Safe Harbor under GDPR):** Under data protection regulations, a corporate Holder has a legal duty to protect its confidential operational data. Executing these mandatory checks before releasing any data payload safe-harbors the Holder from charges of negligence or unauthorized data disclosure.
 ---

##### 9.2.2.2 Impact of Cryptographic Verification on Relying Party Liability

The execution of the mandatory cryptographic checks defined in this chapter directly determines the legal and liability posture of the Relying Party (RP). Under the European Business Wallet framework and eIDAS, performing these verifications shifts liability and protects the RP from negligence claims:

| Verification Check | Cryptographic Fact | Impact on Relying Party Liability |
 | :--- | :--- | :--- |
| **Integrity & Issuer Auth (Steps 1 & 2)** | Proves data has not been modified; validates the cryptographic identity of the issuer. | **Transfers Data-Accuracy Liability to Issuer.** The RP is legally protected against errors or falsehoods in the received data. Liability shifts to the Attestation Provider under eIDAS2 or their published terms. |
| **Temporal & Revocation (Steps 3 & 4)** | Proves the credential was actively valid and unrevoked at the exact moment of the transaction. | **Protects Against Fraud Claims.** Safe-harbors the RP from claims arising from the use of credentials that were valid in the past but have since expired or been revoked. |
| **Device Binding & Presentation Signature (Step 5)** | Proves the holder has possession of the private key associated with the credential and actively authorized this specific session. | **Protects Against Identity Theft & Establishes Safe Harbor.** Explained in detail below. |

#### **Defense Against Identity Theft (Shifts Burden of Proof)**
By verifying the device binding (e.g., via the Key Binding JWT, matching `nonce` and `aud`), the RP proves that the presenter has real-time, hardware-backed control over the private key associated with the credential.

If a malicious actor steals a copy of another company's EBWOID file, they **cannot** generate a valid binding signature without access to that specific wallet's private key. By verifying this binding, the RP completely protects itself from claims of *"failing to prevent obvious credential-sharing or identity theft,"* shifting the burden of proof entirely to the claimant.

#### **Safe Harbor for Data Access and Key Compromise**
Under GDPR and eIDAS, if an RP discloses confidential data or executes a transaction based on a credential where device binding was fully and correctly verified, it is legally deemed to have fulfilled its due diligence. If it is later discovered that the Holder's private key was compromised at the time of the transaction, the liability shifts away from the RP to:
*   The **Holder**, for failing to adequately secure and protect their private key/hardware device.
*   The **Issuer**, if they were notified of the key compromise but failed to add the credential to their revocation list in a timely manner.

#### **Eliminates Sole Negligence under eIDAS (Art 12a / 12b)**
Under eIDAS Article 12a and 12b, a Relying Party has a duty of care to validate credentials. If an RP fails to verify the presentation signature and the corresponding trust chains, they are considered to have accepted an unauthenticated payload. In the event of a security breach or fraudulent transaction, the RP can be held **solely liable** due to technical negligence.

### 9.2 Presentation modes

Remote presentation is in scope. Proximity presentation is not in scope, consistent
with chapter 5, which records the mdoc encoding as out of scope.

### 9.3 Transactional data

This Rulebook defines no transactional data.

## 10 Trust Framework

The trust anchor for this attestation is obtained as described in the branch below
that corresponds to its legal category. The trust anchor location applies in either
case.

**PID, QEAA, PuB-EAA and attestations resolved via Trusted Lists**

The trust anchor is obtained from a Trusted List, as described in section 6.6.3.6
of the ARF main document. The Provider may sign the attestation with an
intermediate signing certificate, in which case the trust anchor is used to verify
that certificate rather than the attestation directly.

**Non-qualified EAA (including S-EAA)**

## 10.1. Relying Party Role ( RP Instance - EUDI Wallet)

The trust anchor is not obtained from a Trusted List of qualified trust service
providers. It is obtained as follows: [CONSORTIUM DEFAULT MECHANISM, TO AGREE].
Authorisation of the Provider to issue this attestation type is then verified by
[PROCEDURE].

A Wallet Unit MAY verify Provider authorisation using the mechanism described in
ISSU_34 of Topic 10 of Annex 2 of the ARF.

## 10.2 EBW Relying Party Role ( EBW Wallet - EBW Wallet)

### 10.2.1 Attestation Chaining

For this category, the attestation is not issued directly by a Qualified Trust Service Provider (QTSP). Instead, trust is established through a **delegated trust model** that chains back to a qualified credential. The process for a Relying Party to establish the trust anchor is as follows:

1.  **Locating the Trust Link:** The EAA Provider **MUST** embed their own European Business Wallet Owner Identity (EBWOID) credential within the header of the issued EAA. This embedded EBWOID serves as the crucial link in the trust chain.

2.  **Verifying the Trust Link:** The Relying Party **MUST** first extract and fully verify the embedded EBWOID. Since the EBWOID is itself a QEAA, its trust anchor is found on the **EU Trusted List of Lists (TLoL)**. This verification confirms that the EAA Provider is a legitimate legal entity, as certified by a QTSP.

3.  **Establishing the EAA's Trust Anchor:** The payload of the verified EBWOID contains the EAA Provider's public signing key (the `signing_key`). This key becomes the **direct trust anchor** for the Non-qualified EAA itself.

4.  **Verifying the EAA:** The Relying Party uses this trust anchor (the `signing_key` from the EBWOID) to perform the cryptographic integrity verification of the EAA.

In this model, trust is not directly established from the TLoL to the EAA, but is delegated from the **TLoL -> QTSP -> EAA Provider's EBWOID -> EAA Provider's Signing Key -> EAA**.

Following successful cryptographic verification, the authorisation of the Provider to issue this specific type of attestation is a business-level decision for the Relying Party, based on its own internal policies and trust lists.

### 10.2.2 QSEAL
[to be described]

### 10.2.3 to be defined according to ADR#336
[to be described]

**Trust anchor location**

The attribute or metadata carrying the trust anchor location contains at least the
URL at which a machine-readable version can be found or looked up.

**Deployment profile**

For QEAAs, trust is established through the X.509 Public Key Infrastructure (PKI) and the applicable Trust List of Licensees (TLOL).
The issuer's certificate chain, including the intermediate certificate contained in the QEAA header, SHALL be validated up to a trusted root certificate. This validation SHALL be performed using the applicable TLOL, taking into account the trust list state applicable at the time of issuance.

Successful certificate chain validation establishes that:
- the issuer's certificate was recognized within the applicable trust framework;
- the issuer's identity has been validated by the supervisory authority during inclusion in the TLOL; and
- the issuer satisfies the trust requirements applicable to QEAAs.

In addition, the Relying Party MAY apply further authorization checks based on its internal policies, such as maintaining a whitelist of accepted QEAA providers.

For EAAs, trust is established through a cryptographic chain anchored in the Electronic Business Wallet Owner Identity Document (EBWOID).
The EBWOID SHALL be included in the header of every EAA. During EBWOID issuance, the EBWOID provider verifies that the public key contained in the EBWOID is owned by the Electronic Business Wallet (EBW) owner.

The Relying Party SHALL verify the EBWOID in accordance with the verification procedure defined in this Rulebook. Upon successful verification, the Relying Party obtains:
- assurance that the EBWOID was issued by an authorized provider and is not self-issued;
- the verified identity of the issuer, including its name and EUID (or another globally unique EBW owner identifier); and
- the public key authorized to verify the EAA signature.

Authorization of the issuer is subsequently determined in accordance with the Relying Party's internal policies. Such authorization MAY be based on locally maintained wallet configuration or on trusted jurisdiction- or domain-specific trust list services that identify issuers authorized for a particular type of EAA



## 10 Trust Framework

The `OrganizationDataCredential` **must** link into the GS1 credential chain as specified in [Section 4](#4-GS1-Trust-Chain):

- When a GLN `KeyCredential` is present in the chain, `credentialSubject.keyAuthorization` (**SHOULD** be present) **must** be a resolvable URL referencing that `KeyCredential`.
- When no GLN `KeyCredential` is present, the `OrganizationDataCredential` **must** reference the matching `GS1CompanyPrefixLicenseCredential` directly (via `credentialSubject.keyAuthorization` or an equivalent resolvable chain link), in the same way a `KeyCredential` references its parent GCP credential via `extendsCredential`.

See [Section 4](#4-GS1-Trust-Chain) for the full set of chain composition and linkage constraints.

**Trust anchor location**

The attribute or metadata carrying the trust anchor location contains at least the URL
at which a machine-readable version can be found or looked up.

### 10.1 GS1 Trust Chain

A complete credential chain for the GLN EAA, i.e. an `OrganizationDataCredential`, **must** consist of at least the following three credentials:

- The `OrganizationDataCredential`
- A matching `GS1CompanyPrefixLicenseCredential` (GCP credential)
- A matching `GS1PrefixLicenseCredential` (Prefix credential)

It **may** also contain:

- A matching GLN `KeyCredential`

The chain, i.e. all credentials in the chain, **must** be verified in order to verify the `OrganizationDataCredential`.

To verify the chain, the verifier **must** check that all cryptographic signatures are valid according to the usual VC verification; see [VC Data Model](https://www.w3.org/TR/vc-data-model-2.0/). Additionally, the following constraints **must** be validated:

- The `OrganizationDataCredential` **must** contain `credentialSubject["gs1:organization"]["gs1:partyGLN"]`, which **must** be the 13-digit (party) GLN of the organization. This string is called `{GLN}` in the following.
- The `OrganizationDataCredential` **should** have an attribute `credentialSubject.keyAuthorization` which references the GLN `KeyCredential` when one is present in the chain. This reference **must** be a resolvable URL.
- When a GLN `KeyCredential` is present in the chain, the `OrganizationDataCredential` **must** be issued by the same entity that issued that `KeyCredential` (same issuer `did`).
- When a GLN `KeyCredential` is present, it **must** reference the matching `GS1CompanyPrefixLicenseCredential` via `credentialSubject.extendsCredential`. This reference **must** be a resolvable URL leading to the GCP credential.
- When the `OrganizationDataCredential` does not reference a GLN `KeyCredential`, it **must** reference a `GS1CompanyPrefixLicenseCredential` directly via `credentialSubject.keyAuthorization` (or an equivalent resolvable chain link), in the same way a `KeyCredential` references the GCP credential via `extendsCredential`.
- When a GLN `KeyCredential` is present, it **must** contain `credentialSubject.id`, which **must** be a URL with path suffix `/417/{GLN}` where `{GLN}` is the same 13-digit GLN as in the `OrganizationDataCredential`.
- The `GS1CompanyPrefixLicenseCredential` **must** contain `credentialSubject["gs1:organization"]["gs1:partyGLN"]`, which **must** match `{GLN}` as specified above.
- The `GS1CompanyPrefixLicenseCredential` **must** reference its parent `GS1PrefixLicenseCredential` via `credentialSubject.extendsCredential`. This reference **must** be a resolvable URL.
- The `GS1PrefixLicenseCredential` **must** be issued by GS1 Global Office (GO) and **must** terminate the license chain (Section 5.2).

GS1-specific `extendsCredential` resolution rules (primary key matching, party GLN vs. additional GLNs) are specified in Section 5.3.4. Trust anchors, issuer roles, and the operational verification workflow are specified in Section 5.

### 10.2 GS1 trust model

This section defines the GS1 Digital License trust hierarchy, root trust anchors, and the operational verification workflow for GLN credentials. [Section 4](#4-GS1-Trust-Chain) defines the **credential chain composition and linkage constraints** normatively; this section explains **why** those constraints establish trust and **how** Relying Parties apply them in practice. Section 4.1 describes the **issuance process**.


#### 10.2.1 Trust hierarchy and credential chain

GS1 identity and licensing trust is rooted at **GS1 Global Office (GO)**. GO issues `GS1PrefixLicenseCredential` credentials to **Member Organizations (MOs)**. Each MO issues `GS1CompanyPrefixLicenseCredential` credentials to **Member Companies (MCs)** within its jurisdiction; each company prefix license **mandatorily** includes the company's main **party GLN** in `credentialSubject.organization.gs1:partyGLN` and no other GLNs. A licensed MC (or MO, when policy allows) may then issue GLN **`KeyCredential`** and companion **`OrganizationDataCredential`** pairs for each GLN commissioned under the prefix (and **MAY** also issue a `KeyCredential` for the party GLN itself).

The normative rules for which credentials **must** be present, how they link together, and what verifiers **must** check are defined in [Section 4](#4-GS1-Trust-Chain). At minimum, every valid chain contains an `OrganizationDataCredential`, a matching `GS1CompanyPrefixLicenseCredential`, and a matching `GS1PrefixLicenseCredential`; a GLN `KeyCredential` **may** additionally be present.

```
GS1 Global Office (root trust anchor)
  └─ GS1PrefixLicenseCredential  →  Member Organization DID
       └─ GS1CompanyPrefixLicenseCredential  →  Member Company DID
            │  (mandatory party GLN in organization.gs1:partyGLN)
            ├─ OrganizationDataCredential (party GLN; keyAuthorization → GCP when no KeyCredential)
            ├─ KeyCredential (party GLN; optional)
            │    └─ OrganizationDataCredential (keyAuthorization → KeyCredential)
            └─ KeyCredential (each additional GLN)
                 └─ OrganizationDataCredential (keyAuthorization → KeyCredential)
```

License credentials and GLN `KeyCredential`s link to their parent via **`extendsCredential`** (Mandatory per GS1 Digital Licenses). `OrganizationDataCredential`s link into the chain via **`keyAuthorization`**, referencing either the GLN `KeyCredential` or, when absent, the `GS1CompanyPrefixLicenseCredential` directly (Section 4). Data credentials **must** carry `keyAuthorization` to derive trust in the declared organization data from the GS1 key or prefix license.

The party GLN **MAY** be verified directly from the company prefix license without a `KeyCredential`; all other GLNs under the prefix require a valid GLN `KeyCredential` (Section 5.3.4).

**Company Prefix (`licenceKey`):** The attestation attribute `licenceKey` is not stored directly on the GLN credentials; verifiers derive it by resolving the chain (Section 4) to the `GS1CompanyPrefixLicenseCredential` and reading `licenseValue`.

#### 10.2.2 Root trust anchors and issuer DIDs

| Anchor | Identifier / location | Purpose |
| --- | --- | --- |
| **GS1 Global Office DID** | `did:web:vc.gs1.org` (`did:web:vc-st.gs1.org` for staging environment) | Root issuer for `GS1PrefixLicenseCredential`; DID document publishes assertion keys |
| **Member Organization DID** | MO-specific `did:web:` (e.g. national GS1 body) | Issues company prefix licenses and **MAY** issue GLN credentials |
| **Member Company DID** | MC `did:web:` registered with MO | Subject of company prefix license; **MAY** issue GLN credentials when authorized |
| **Published credentials** | Resolvable credential URLs (e.g. `https://vc.gs1.org/...`, MO registry endpoints) | Chain resolution and signature verification |
| **GS1 contexts & schemas** | `https://ref.gs1.org/gs1/vc/*`, `https://id.gs1.org/vc/schema/v1/*` | Type definitions and JSON Schema validation |
| **GS1 Web Vocabulary** | `https://ref.gs1.org/voc/` | Organization and address semantics (Section 5.3.3 extension) |

Verifiers **MUST** treat GO as the ultimate trust root: every valid GLN credential chain **MUST** terminate at a `GS1PrefixLicenseCredential` whose `issuer.id` resolves to a GO-controlled DID `did:web:vc.gs1.org` with a valid signature of an assertion allowed key.

**Roles:**

| Role | Trust responsibility |
| --- | --- |
| **GS1 Global Office** | Root of trust; issues prefix licenses to MOs; maintains GO DID document and revocation infrastructure |
| **Member Organization (MO)** | Regional licensing authority; issues company prefix licenses; **MAY** issue GLN credential pairs |
| **Member Company (MC)** | Licensee; **MAY** issue GLN credential pairs for GLNs under its prefix when MO policy permits |
| **Business Wallet (holder)** | Stores credentials; presents to Relying Parties via OpenID4VP |
| **Relying Party (verifier)** | Validates the credential chain (Section 4), status, and attribute integrity (Sections 5.3.4, 5.3, 6) |

#### 10.2.3 Verification obligations

When a Relying Party receives a GLN attestation, it **MUST** validate the complete credential chain according to [Section 4](#4-GS1-Trust-Chain) before trusting the `OrganizationDataCredential`. The following operational steps apply in addition to the Section 4 constraints:

When the attestation is encoded as W3C VCDM (Section 3.3), the Relying Party **MUST** perform the following trust checks in order:

1. **Chain validation (Section 4)**, Resolve and validate all credentials in the chain: verify signatures, linkage constraints (`keyAuthorization`, `extendsCredential`), and `{GLN}` consistency across credentials.
2. **Temporal validity**, `validFrom` **MUST NOT** be in the future; `validUntil` (if present) **MUST NOT** be expired.
3. **GLN assignment (Section 5.3.4)**, If the attested GLN is the party GLN, verify it against `GS1CompanyPrefixLicenseCredential` `organization.gs1:partyGLN` **or** a valid GLN `KeyCredential` for the same GLN. For any other GLN, apply GLN `KeyCredential` rules (`extendsCredential`, issuer/subject matching, primary-key prefix rules) per [Validating GS1 ID Key Credentials](https://gs1.github.io/GS1DigitalLicenses/validating_keys.html).
4. **License chain resolution**, Recursively resolve and validate each `extendsCredential` reference back to a GO-issued `GS1PrefixLicenseCredential` per [Validating GS1 License Credentials](https://gs1.github.io/GS1DigitalLicenses/license_validation.html).
5. **Revocation (Section 6)**, Check revocation status on every credential in the chain. A revoked link invalidates the entire chain.
6. **Attribute integrity**, Validate Section 2 mandatory attributes, including GLN check digit and prefix consistency (Section 2.8).

When the attestation is encoded as SD-JWT VC (Section 3.2), the Relying Party **MUST** apply the base verification process (Section 4.2), validate the embedded W3C VCDM payload structure per [RFC 9901] Appendix A.4, validate revocation via the SD-JWT `status` claim only (Section 3.2.2), and **MAY** use `trust_anchor_url` (Section 5.4) to locate supplementary trust metadata. The underlying GS1 credential chain validation per Section 4 remains applicable when cross-checking against published GS1 credentials referenced via `credentialSubject.keyAuthorization` and `extendsCredential`.

#### 10.2.4 Trust anchor metadata (`trust_anchor_url`)

GLN attestations **MAY** include the optional `trust_anchor_url` metadata attribute (Section 2.6). When present, it **SHOULD** point to a document that helps verifiers establish issuer authorization within the WeBuild / EUBW trust framework, for example, a GS1 MO entry in a consortium trust list, GO DID document, or MO-published trust policy.

`trust_anchor_url` supplements but does **not replace** GS1 chain validation: verifiers **MUST** still resolve and validate the credential chain per [Section 4](#4-GS1-Trust-Chain) regardless of whether `trust_anchor_url` is present.

#### 10.2.5 Relationship to WeBuild and EUBW

Within the WeBuild KYS workflow, the GLN attestation acts as an **Electronic Attestation of Attributes (EAA)** when issued by GS1 or an authorized MO (Section 7.2.4). The GS1 trust model provides **authentic-source** assurance for organization identity and GLN assignment; it does not, by itself, satisfy broader KYS obligations (e.g. beneficial ownership, financial standing) covered by other rulebooks in the WeBuild catalog.

Relying Parties integrating GLN attestations into EUBW-compliant KYS flows **SHOULD** treat a valid GS1 credential chain (Section 4) as evidence that the presented GLN and organization attributes originate from an authorized GS1 issuer, subject to the verification obligations in Sections 4, 5.3, and 6.

## 11 References

| **Item Reference** | **Standard name/details** |
| --- | --- |
| [CIR 2024/2979] | Commission Implementing Regulation (EU) 2024/2979, integrity and core functionality |
| [ETSI TS 119 461] | Policy and security requirements for trust service components providing identity proofing of trust service subjects |
| [ETSI TS 119 471] | Policy and security requirements for EAA service providers |
| [ETSI TS 119 472-1] | Profiles for Electronic Attestations of Attributes; Part 1 - General requirements |
| [OpenID4VCI] | OpenID for Verifiable Credential Issuance |
| [OpenID4VP] | OpenID for Verifiable Presentations |
| [European Digital Identity Regulation] | [Regulation (EU) 2024/1183](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202401183) of the European Parliament and of the Council of 11 April 2024 amending Regulation (EU) No 910/2014 as regards establishing the European Digital Identity Framework |
| [HAIP] | Yasuda, K. et al, OpenID4VC High Assurance Interoperability Profile, OpenId Foundation, Version draft-03 |
| [IANA-JWT-Claims] | IANA JSON Web Token Claims Registry. Available: https://www.iana.org/assignments/jwt/jwt.xhtml |
| [ISO/IEC 18013-5] | ISO/IEC 18013-5, Personal identification, ISO-compliant driving licence - Part 5: Mobile driving licence (mDL) application, First edition, 2021-09 |
| [ISO 4217] | ISO 4217, Currency codes. Available: https://www.iso.org/iso-4217-currency-codes.html |
| [ISO 8601] | ISO 8601, Date and time format. Available: https://www.iso.org/iso-8601-date-and-time-format.html |
| [OIDC] | Sakimura, N. et al., "OpenID Connect Core 1.0", OpenID Foundation. Available: https://openid.net/specs/openid-connect-core-1_0.html |
| [RFC 2119] | RFC 2119, Key words for use in RFCs to Indicate Requirement Levels, S. Bradner, March 1997 |
| [RFC 3339] | RFC 3339, Date and Time on the Internet: Timestamps, G. Klyne et al., July 2002 |
| [RFC 8610] | RFC 8610, Concise Data Definition Language (CDDL): A Notational Convention to Express Concise Binary Object Representation (CBOR) and JSON Data Structures, H. Birkholz et al., June 2019 |
| [RFC 8943] | RFC 8943, Concise Binary Object Representation (CBOR) Tags for Date, M. Jones et al., November 2020 |
| [RFC 8949] | RFC 8949, Concise Binary Object Representation (CBOR), C. Bormann et al., December 2020 |
| [SD-JWT VC] | SD-JWT-based Verifiable Credentials (SD-JWT VC). Available: https://datatracker.ietf.org/doc/draft-ietf-oauth-sd-jwt-vc/, version draft-ietf-oauth-sd-jwt-vc-09 |
| [Topic 7] | ARF Annex 2 - Topic 7 - Attestation revocation and revocation checking. Available: https://eu-digital-identity-wallet.github.io/eudi-doc-architecture-and-reference-framework/latest/annexes/annex-2/annex-2-high-level-requirements/#a237-topic-7-attestation-revocation-and-revocation-checking |
