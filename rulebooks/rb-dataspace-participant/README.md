# Attestation Rulebook for attestations of type Dataspace Participant Credential

Category: non-qualified EAA

*This WE BUILD Rulebook specifies the Data Space Membership Credential used in the WE BUILD Supply
Chain 2 (SC2) MVP+ scenario "seamless onboarding", piloted by the Data Sharing Initiatives (DSI)
DjustConnect (ILVO), DADS (ITC) and Tritom (Dataspace Europe) and the common agriculture dataspace
"Agri-X". The credential is the iSHARE Dataspace Participant Credential, issued by iSHARE from its
Participant Registry.*

- Author(s): Ángel Rodríguez Fernández, [iSHARE Foundation](https://ishare.eu)
- Previous authors: none

| Version | Date | Description |
| --- | --- | --- |
| 01 | 2026-12-11 | Initial Rulebook, derived from the SC2 MVP+ attestation description, version 1.1. |

**Written against:** ARF version 3.0.0, WE BUILD template version 1.0 (generic)

**Feedback:** https://github.com/webuild-consortium/webuild-attestation-rulebooks-catalog/issues. Alternatively, contact the Supply Chain 2 contact points in WE BUILD.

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
- [6 Protocols](#6-protocols)
   * [6.1 Issuance](#61-issuance)
   * [6.2 Presentation](#62-presentation)
- [7 Issuance](#7-issuance)
   * [7.1 Holder Key Binding at Issuance (Wallet Binding)](#71-holder-key-binding-at-issuance-wallet-binding)
   * [7.2 Issuance Policy](#72-issuance-policy)
   * [7.3 Lifecycle management](#73-lifecycle-management)
   * [7.4 Embedded disclosure policy](#74-embedded-disclosure-policy)
- [8 Revocation](#8-revocation)
- [9 Request, Presentation and Verification](#9-request-presentation-and-verification)
   * [9.1 Relying Party Role (RP Instance - EUDI Wallet)](#91-relying-party-role-rp-instance---eudi-wallet)
   * [9.2 EBW Relying Party Role (EBW Wallet - EBW Wallet)](#92-ebw-relying-party-role-ebw-wallet---ebw-wallet)
   * [9.3 Presentation modes](#93-presentation-modes)
   * [9.4 Transactional data](#94-transactional-data)
- [10 Trust Framework](#10-trust-framework)
   * [10.1 Relying Party Role (RP Instance - EUDI Wallet)](#101-relying-party-role-rp-instance---eudi-wallet)
   * [10.2 EBW Relying Party Role (EBW Wallet - EBW Wallet)](#102-ebw-relying-party-role-ebw-wallet---ebw-wallet)
- [11 References](#11-references)


## 1 Introduction

### 1.1 Document scope and purpose

The Data Space Membership Credential expresses that an organisation is a member of a data space,
which roles it holds there, and which governance rulebook it has accepted. The data space is either
a Data Sharing Initiative (DSI) or the common agriculture dataspace Agri-X. The credential exists to
enable *seamless onboarding*: what was established when an organisation joined one DSI is trusted
and not requested again when it joins a further DSI, or a data space outside Agri-X.

The credential is the iSHARE Dataspace Participant Credential. Its attributes, their names and
their structure are those of the iSHARE version 3 schema, so that the credential is interoperable
with iSHARE-based data spaces. This Rulebook specifies how the SC2 use case uses them.

* **Real-world fact expressed:** membership of one data space, a DSI or Agri-X, the roles held in
  it, and acceptance of its governance rulebook. Each credential attests one membership. An
  organisation holds one credential for each DSI it has joined and one for Agri-X.
* **Issuer:** iSHARE, as operator of the Participant Registry, on registration of the membership by
  the DSI through which the organisation was onboarded. That DSI is recorded in the credential as
  registrar of each role and agreement.
* **Holders:** organisations (legal persons) participating in a DSI or in Agri-X, holding the
  credential in a European Business Wallet. Natural persons are out of scope.
* **Relying parties:** data spaces that verify membership and roles during onboarding: the three
  DSIs within Agri-X, and data spaces outside Agri-X. In MVP+ the verification is performed by the
  iSHARE verifier, in the onboarding flow of the DSI concerned.
* **Use case:** WE BUILD SC2 MVP+ "seamless onboarding". At a first onboarding the organisation
  presents its EBW-OID and receives the membership credential of that DSI and the Agri-X membership
  credential. At a further DSI it presents the EBW-OID together with the Agri-X membership
  credential, and only the requirements specific to that DSI are requested.
* **Source document:** *SC2 MVP+ attestation description*, version 1.1 [SC2 MVP+ attestation description].
* **Not intended for:** proving the identity of the organisation, which is done by the EBW-OID
  presented with the credential; attesting adherence to a trust framework; expressing data rights or
  data usage licences; use in data-sharing transactions.

### 1.2 Document structure

Chapter 2 states how this Rulebook complies with the applicable regulatory and
architectural requirements. Chapter 3 specifies the attestation attributes and
chapter 4 the metadata, both in an encoding-independent manner, each referencing
the machine-readable schema artefacts that define their encoding. Chapter 5 lists
the attestation formats supported. Chapter 6 lists the issuance and presentation
protocols supported. Chapter 7 specifies issuance, including binding and lifecycle
management. Chapter 8 specifies revocation. Chapter 9 specifies presentation.
Chapter 10 specifies the trust framework, including how trust anchors are
obtained. Chapter 11 lists references.

Chapters 5 and 6 identify formats and protocols only. The substantive rules for
issuance and presentation are in chapters 7 and 9 respectively, and are not
repeated in chapters 5 and 6.

### 1.3 Key words

This document uses the capitalised key words 'SHALL', 'SHOULD' and 'MAY' as
specified in [RFC 2119], to indicate requirements, recommendations and options.
In addition, 'must' (non-capitalised) indicates an external constraint, that is, a
requirement mandated by an external document rather than by this document. The
word 'can' indicates a capability. Other words such as 'will', 'is' and 'are' are
statements of fact.

### 1.4 Terminology

This document uses the terminology specified in Annex 1 of the ARF.

| Term | Definition | Source |
| --- | --- | --- |
| Data Sharing Initiative (DSI) | An operational data-sharing platform whose members exchange data under a common governance rulebook; in this Rulebook DjustConnect, DADS and Tritom. | WE BUILD SC2 use case |
| Agri-X | The common agriculture dataspace, envisaged as a federation of DSIs. | WE BUILD SC2 use case |
| Data space | In this Rulebook, a DSI or Agri-X: the unit of which a membership is attested. | WE BUILD SC2 use case |
| Governance rulebook | The rules a member of a data space accepts on joining it, referenced by the `rulebook` object and by the agreement that records its acceptance. | WE BUILD SC2 use case |
| Participant Registry | The registry, operated by iSHARE, that records the participants, their memberships, roles and accepted agreements, and from which the credential is issued. | iSHARE Trust Framework |
| Registrar | The party that registered a role or an agreement in the Participant Registry; in this Rulebook the DSI through whose onboarding the organisation was admitted. Named by `registrarId`. | iSHARE Trust Framework |
| EBW-OID | European Business Wallet Owner Identification Data, the attestation identifying the organisation that owns a European Business Wallet. | `rb-ebwoid` |
| EUID | The European Unique Identifier of a legal person, carried in the EBW-OID. Written in this Rulebook as a URN, `urn:euid:<EUID>`. | `rb-ebwoid` |

## 2 Compliance

This chapter states how this Rulebook complies with the Architecture and Reference
Framework and with the applicable Regulations. Sections 2.1 and 2.2 follow from the
legal category of this attestation. Section 2.3 maps each applicable requirement to
the section that satisfies it.

### 2.1 Compliance statement

This Rulebook complies with the applicable requirements of Topic 12, Attestation
Rulebooks, in Annex 2 of the Architecture and Reference Framework, version 3.0.0. It
uses the terminology of Annex 1 of the ARF.

### 2.2 Regulatory basis

The regulatory basis below is the one applicable to the legal category of this
attestation.

**Non-qualified EAA**

This attestation is not a qualified electronic attestation of attributes. The data
described in Annex V points b, c and e of Regulation (EU) 2024/1183 is addressed as
required by EW-DM-12-018 and as recommended by EW-DM-12-020 and EW-DM-12-022.
Where a recommendation is not followed, the reason is stated below.

Both recommendations are followed: point c through the subject identifier `id` (section 3.2), which
carries the EUID of the organisation, and point e through the validity metadata (section 4.1).

### 2.3 Traceability

Every applicable requirement mapped to the section that satisfies it. Mark a
requirement not applicable only with a stated reason. No blank rows at submission.

| Requirement | Legacy ID | Applies | Satisfied in section | Note |
| --- | --- | --- | --- | --- |
| EW-DM-12-001 | ARB_01a | no | 5.3 | Not issued in the W3C VCDM format in this version; see section 5.3 |
| EW-DM-12-002 | ARB_01b | yes | 5.1 | SD-JWT VC following the HAIP profile |
| EW-DM-12-003 | ARB_02 | no | 5.2 | Proximity presentation is not in scope; no mdoc encoding |
| EW-DM-12-005 | ARB_04 | no | 5.3 | Not issued in the W3C VCDM format in this version |
| EW-DM-12-006 | ARB_05 | yes | 5 | Unique `vct` for this attestation type |
| EW-DM-12-007 | ARB_06 | yes | 3 | Attributes defined independently of encoding |
| EW-DM-12-008 | ARB_06a | no | 5.2 | No mdoc encoding is defined |
| EW-DM-12-009 | ARB_06b | yes | 5.1 | SD-JWT VC claim naming |
| EW-DM-12-010 | ARB_07 | yes | 3.1 | Attributes are those of the iSHARE version 3 Dataspace Participant schema; role values are taken from the European Business Wallet Vocabulary |
| EW-DM-12-012 | ARB_09 | yes | 3, 4 | Mandatory, optional and conditional stated per attribute |
| EW-DM-12-013 | ARB_10 | no | 3.1 | No domestic namespace is defined |
| EW-DM-12-014 | ARB_11 | no | 2.2 | Annex V and VII point a apply to QEAA and PuB-EAA |
| EW-DM-12-015 | ARB_12 | yes | 4.1 | EAA indication through `attestation_legal_category` |
| EW-DM-12-016 / EW-DM-12-017 / EW-DM-12-018 | ARB_13 / ARB_14 / ARB_15 | yes | 2.2, 4.1 | Point b through the issuer metadata |
| EW-DM-12-019 / EW-DM-12-020 | ARB_16 / ARB_17 | yes | 2.2, 3.2 | Point c, recommendation for non-qualified EAA, through the subject identifier `id` |
| EW-DM-12-021 / EW-DM-12-022 | ARB_18 / ARB_19 | yes | 2.2, 4.1 | Point e through the validity metadata |
| EW-DM-12-023 / EW-DM-12-024 | ARB_20 / ARB_21 | yes | 10 | Certificate chain carried with the attestation and resolved against the WE BUILD List of Trusted Entities |
| EW-DM-12-030 | ARB_26 | yes | 10 | Trust anchor published through the WE BUILD List of Trusted Entities |
| EW-DM-12-031 | ARB_27 | no | 7.1 | The holder is a legal person; the Relying Party verifies the EBW-OID presented with the credential, not a PID |
| EW-DM-12-032 | ARB_28 | no | 7.1 | `cryptographically_bound_to` is not used |
| EW-DM-12-034 | ARB_30 | yes | 3.2, 3.3, 3.4 | Selective disclosure stated per attribute |
| EW-DM-12-035 | ARB_31 | no | 3.1 | No Claim Selective Disclosure Metadata document is used |
| EW-DM-12-038 | ARB_34 | yes | 7.1 | Device-bound through the holder key in `cnf` |

## 3 Attestation attributes

Attributes are defined here in an encoding-independent manner (EW-DM-12-007). The
authoritative encoding lives in the machine-readable schema artefacts referenced in
section 3.1, not in this document. Do not paste schema fragments into the prose,
they will drift.

### 3.1 Introduction

The Data Space Membership Credential is a **non-qualified EAA**. It is the iSHARE Dataspace
Participant Credential and follows the iSHARE version 3 schema for that credential exactly; the
objects the schema references, data space, rulebook, role and agreement, carry only the fields
defined for them. The schema is published and maintained by iSHARE. In this use case the credential
is called the Data Space Membership Credential.

Three decisions shape the attribute set.

* **One membership per credential.** The memberships of an organisation are granted independently
  and can be revoked independently. Each is therefore issued as a separate credential, whose
  `dataspaces` array has exactly one entry. When an organisation later joins a further DSI, a
  separate credential is issued for that membership and the credentials issued earlier remain
  unchanged.
* **No identity in the credential.** The credential states membership, roles and rulebook
  acceptance. It carries no legal name and no further identifiers of the organisation. These are
  proven by the EBW-OID presented with the credential, and, where a DSI requires it, by the VAT-ID
  attestation. The credential is tied to the EBW-OID by the EUID (IR-09).
* **The onboarding DSI is recorded.** iSHARE issues the credential, and the DSI through whose
  onboarding the organisation was admitted is recorded as `registrarId` on each role and each
  agreement. The DSI is accountable for the admission. iSHARE, as operator of the Participant
  Registry and as issuer, is accountable for attesting what the registry records and for the
  issuance and status of the credential.

**Logical model.** The credential is structured as follows:

* `id` identifies the organisation by its EUID, written as a URN.
* `dataspaces` holds the one membership the credential attests. The entry is identified by its own
  `id`, the URL of the DSI or of Agri-X, and carries `legalAdherence` and the validity of the
  membership.
* `dataspaces[].rulebook` names the governance rulebook accepted: its identifier, name, version and
  location.
* `dataspaces[].roles` lists the roles held in the data space, each with its level of assurance,
  the outcome of the checks made at onboarding, its own validity and its registrar.
* `dataspaces[].agreements` lists the agreements accepted, including the acceptance of the
  rulebook, each with the hash of the accepted document, its own validity and its registrar.

Standard credential metadata (issuer, issuance time, validity, status, credential identifier,
holder key) is defined in chapter 4.

**Mapping from the MVP Membership Credential.** The MVP scenario used the attestation specified in
`rb-ds-membership`. The table shows where each of its attributes is carried in this attestation.

| MVP attribute | Carried here by | Note |
| --- | --- | --- |
| `member.legalIdentifier` | `id` | The EUID, as a URN |
| `member.legalName` | not carried | Taken from the EBW-OID presented with the credential |
| `member.identifier` | not carried | A VAT number is proven by the VAT-ID attestation |
| `memberOf` | `dataspaces[].id` | A URL; one data space per credential |
| `role` | `dataspaces[].roles[].type` | Objects rather than IRIs alone; the same IRIs |
| `termsOfUse.url` | `dataspaces[].rulebook.url` | |
| `termsOfUse.version` | `dataspaces[].rulebook.version` | |
| `termsOfUse.hash` | `dataspaces[].agreements[].verificationHash` | |
| `termsOfUse.acceptedAt` | `dataspaces[].agreements[].validFrom` | |
| `onboardedBy` | `registrarId` of each role and agreement | The DSI that onboarded the organisation |
| `attestation_legal_category` | `attestation_legal_category` | Unchanged. Section 4.1 |
| `evidence` | not carried | The identity attestations are presented with the credential |

*Sections 3.2 to 4.3 define the attributes and metadata in an encoding-independent manner. Code
lists are in section 4.4 and integrity rules in section 4.5.*

**Schema artefacts.**

| Format | Identifier | Schema artefact | Version | Location |
| --- | --- | --- | --- | --- |
| SD-JWT VC | `vct` `https://schemas.ishare.eu/vct/v3/dataspace-participant` | JSON schema | 0.1.0 | [`data-schemas/sd-jwt/dataspace-participant-sd-jwt.json`](../../data-schemas/sd-jwt/dataspace-participant-sd-jwt.json) |

The schema artefacts referenced above are normative for encoding. Where this document
and a referenced artefact disagree, the artefact prevails for encoding questions and
this document prevails for semantics, presence and disclosure rules. Each artefact
SHALL be versioned and immutably addressable. Versioning of the artefacts SHALL align
on major releases.

Note on selective disclosure: for SD-JWT VC, whether a claim is selectively
disclosable is stated in the tables below, not in the schema (EW-DM-12-034). No Claim
Selective Disclosure Metadata document is used (EW-DM-12-035).

Supporting, non-normative artefacts: a sample payload
([`dataspace-participant-sd-jwt-sample.json`](../../data-schemas/sd-jwt/sample-data/dataspace-participant-sd-jwt-sample.json)),
and the iSHARE version 3 schema and JSON-LD context that define the data model,
<https://schemas.ishare.eu/v3/dataspace-participant/schema.json> and
<https://schemas.ishare.eu/v3/dataspace-participant/context.jsonld>. The Type Metadata of the
`vct` will be published by iSHARE (see the dependencies in chapter 10).

### 3.2 Mandatory attributes

Attributes that SHALL be present in every attestation of this type.

The iSHARE schema requires `id`, `dataspaces`, and, in a data space entry, `id` and
`legalAdherence`. The other attributes below are optional in the schema and are required by this
Rulebook.

| Data identifier | Semantic reference | Definition | Data type | Selectively disclosable | Example value |
| --- | --- | --- | --- | --- | --- |
| `id` | @id | The organisation that holds the membership, identified by its EUID, taken from the EBW-OID and written as a URN. The primary identifier for correlation across DSIs (IR-02). | string (`urn:euid:…`) | no | `urn:euid:BEEBR.0745123456` |
| `dataspaces` | [dataspaces](https://schemas.ishare.eu/vocab#dataspaces) | The membership attested. An array with exactly one entry: the DSI or Agri-X. Object, see 3.2.1. | array of one object | no | *see 3.2.1* |

#### 3.2.1 `dataspaces[]` entry

| Data identifier | Semantic reference | Definition | Data type | Optionality | Selectively disclosable | Example value |
| --- | --- | --- | --- | --- | --- | --- |
| `id` | @id | URL identifying the DSI or the Agri-X data space. See code list 4.4. | string (URL) | M | no | `https://agri-x.eu/` |
| `legalAdherence` | [legalAdherence](https://schemas.ishare.eu/vocab#legalAdherence) | Whether the organisation has legally adhered to the rulebook of the data space. See code list 4.4. | string | M | no | `yes` |
| `rulebook` | [rulebook](https://schemas.ishare.eu/vocab#rulebook) | The governance rulebook accepted. Object, see 3.2.2. | object | M | no | *see 3.2.2* |
| `roles` | [dataspaceRoles](https://schemas.ishare.eu/vocab#dataspaceRoles) | The roles held in this data space. At least one. Objects, see 3.2.3. | array of objects | M | yes, per element | *see 3.2.3* |
| `agreements` | [dataspaceAgreements](https://schemas.ishare.eu/vocab#dataspaceAgreements) | The agreements accepted, including the acceptance of the rulebook. At least one. Objects, see 3.2.4. | array of objects | M | yes, per element | *see 3.2.4* |
| `validFrom` | [validFrom](https://schemas.ishare.eu/vocab#validFrom) | Start of the membership. | datetime | M | no | `2026-10-02T09:00:00Z` |

The validity of a membership is carried by `validFrom` and `validUntil` of its entry; each role
and each agreement carries its own.

#### 3.2.2 `dataspaces[].rulebook` object

| Data identifier | Semantic reference | Definition | Data type | Optionality | Selectively disclosable | Example value |
| --- | --- | --- | --- | --- | --- | --- |
| `id` | @id | Identifier of the rulebook: its URL. | string (URL) | M | no | `https://agri-x.eu/rulebook/v1.0/index.html` |
| `name` | [name](https://schema.org/name) | Human-readable name of the rulebook. | string | M | no | `Agri-X Data Space Rulebook` |
| `version` | [version](https://schemas.ishare.eu/vocab#version) | Version accepted by the organisation. | string | M | no | `v1.0` |
| `url` | [url](https://schemas.ishare.eu/vocab#url) | Location of the rulebook document. | string (URL) | M | no | `https://agri-x.eu/rulebook/v1.0/index.html` |

#### 3.2.3 `dataspaces[].roles[]` object

Each role is one selectively disclosable element. Its members are disclosed together.

| Data identifier | Semantic reference | Definition | Data type | Optionality | Selectively disclosable | Example value |
| --- | --- | --- | --- | --- | --- | --- |
| `id` | @id | Identifier of this role assignment. | string (`urn:uuid:…`) | M | with the role | `urn:uuid:5b7e1d22-0c4a-4f8b-9e63-2d81a7c0f519` |
| `type` | @type | The role, as an absolute IRI. See code list 4.4. | string (IRI) | M | with the role | `https://w3id.org/ebwv#DataRightsHolder` |
| `loa` | [loa](https://schemas.ishare.eu/vocab#loa) | Level of assurance of the role assignment. See code list 4.4. | string | M | with the role | `substantial` |
| `compliancyVerified` | [compliancyVerified](https://schemas.ishare.eu/vocab#compliancyVerified) | Whether the onboarding DSI has verified that the organisation fulfils the requirements of the role. In this pilot these are verification of the required identity attestations and acceptance of the applicable rulebook. See code list 4.4. | string | M | with the role | `yes` |
| `legalAdherence` | [legalAdherence](https://schemas.ishare.eu/vocab#legalAdherence) | Whether the organisation has accepted the applicable rulebook. The acceptance is recorded in `agreements` of the same entry. See code list 4.4. | string | M | with the role | `yes` |
| `validFrom` | [validFrom](https://schemas.ishare.eu/vocab#validFrom) | Start of the role assignment. | datetime | M | with the role | `2026-10-02T09:00:00Z` |
| `validUntil` | [validUntil](https://schemas.ishare.eu/vocab#validUntil) | End of the role assignment. | datetime | M | with the role | `2027-10-02T09:00:00Z` |
| `registrarId` | [registrarId](https://schemas.ishare.eu/vocab#registrarId) | The registering party: the DSI through whose onboarding the role was registered, identified by the EUID of its operator, written as a URN (IR-12). | string (`urn:euid:…`) | M | with the role | `urn:euid:BEEBR.0123456789` |

The onboarding DSI determines `compliancyVerified` and `legalAdherence` at onboarding and, as
registrar, is accountable for their accuracy. iSHARE records them in the Participant Registry and
attests them as issuer.

#### 3.2.4 `dataspaces[].agreements[]` object

Each agreement is one selectively disclosable element. Its members are disclosed together. This is
where the acceptance of the rulebook is recorded.

| Data identifier | Semantic reference | Definition | Data type | Optionality | Selectively disclosable | Example value |
| --- | --- | --- | --- | --- | --- | --- |
| `id` | @id | Identifier of this agreement acceptance. | string (`urn:uuid:…`) | M | with the agreement | `urn:uuid:7d3c9a41-2e85-4b10-a6f2-4c09e8b1d376` |
| `type` | @type | Agreement type identifier, as an absolute IRI. See code list 4.4. | string (IRI) | M | with the agreement | `https://agri-x.eu/rulebook#RulebookAcceptance` |
| `typeName` | [typeName](https://schemas.ishare.eu/vocab#typeName) | Human-readable agreement name. | string | M | with the agreement | `Agri-X Rulebook Acceptance` |
| `title` | [title](https://schemas.ishare.eu/vocab#title) | Title of the agreement. | string | M | with the agreement | `Agri-X Data Space Rulebook v1.0` |
| `verificationHash` | [verificationHash](https://schemas.ishare.eu/vocab#verificationHash) | SHA-256 of the accepted document, hex-encoded (IR-07). | string (64 hexadecimal characters) | M | with the agreement | `4e07a3c1…f2a83` |
| `validFrom` | [validFrom](https://schemas.ishare.eu/vocab#validFrom) | When the agreement was accepted. | datetime | M | with the agreement | `2026-10-02T08:59:00Z` |
| `validUntil` | [validUntil](https://schemas.ishare.eu/vocab#validUntil) | End of the acceptance; not later than the end of the validity of the credential. | datetime | M | with the agreement | `2027-10-02T09:00:00Z` |
| `registrarId` | [registrarId](https://schemas.ishare.eu/vocab#registrarId) | The registering party: the DSI through whose onboarding the agreement was accepted, identified by the EUID of its operator, written as a URN (IR-12). | string (`urn:euid:…`) | M | with the agreement | `urn:euid:BEEBR.0123456789` |

### 3.3 Optional attributes

Attributes the Provider MAY include at its discretion.

| Data identifier | Semantic reference | Definition | Data type | Selectively disclosable | Example value |
| --- | --- | --- | --- | --- | --- |
| `dataspaces[].rulebook.defUrl` | [defUrl](https://schemas.ishare.eu/vocab#defUrl) | Machine-readable, version-frozen definition of the rulebook, where one is available. | string (URL) | no | `https://agri-x.eu/rulebook/v1.0/def.json` |
| `dataspaces[].roles[].typeName` | [typeName](https://schemas.ishare.eu/vocab#typeName) | Human-readable role name. | string | with the role | `Data Rights Holder` |

The iSHARE schema defines further optional attributes that this use case does not use:
`capabilityUrl`, `additionalInfo` and `authRegistries` in a data space entry, and `dataspaceId` in a
role and in an agreement. `dataspaceId` is not needed, because each role and agreement sits inside
its data space entry.

### 3.4 Conditional attributes

Attributes required only when a stated condition holds. State the condition
explicitly in the definition, not in a footnote.

| Data identifier | Semantic reference | Definition | Condition | Data type | Selectively disclosable | Example value |
| --- | --- | --- | --- | --- | --- | --- |
| `dataspaces[].validUntil` | [validUntil](https://schemas.ishare.eu/vocab#validUntil) | End of the membership. | SHALL be present where an end date is set for the membership. | datetime | no | `2027-10-02T09:00:00Z` |

## 4 Metadata

Metadata describes the attestation rather than its subject. Use the same schema
artefacts referenced in section 3.1.

### 4.1 Mandatory metadata

**Legal category.** This Rulebook retains the `attestation_legal_category` attribute, with the
value `EAA`, as the attestation description of the credential specifies it
[SC2 MVP+ attestation description] and as the Membership Credential Rulebook of the same use case,
`rb-ds-membership`, does. Section 4.1 of the generic template replaces it with the `category`
attribute of [ETSI TS 119 472-1]. The deviation is recorded for the rulebook quality assurance
group. For the same reason the fixed text of section 4.1 of the template, which introduces
`category` and states that `attestation_legal_category` SHALL NOT be used, is not reproduced here.

`attestation_legal_category` SHALL NOT be selectively disclosable.

| Data identifier | Semantic reference | Definition | Data type | Example value |
| --- | --- | --- | --- | --- |
| `attestation_legal_category` | [attestationLegalCategory](https://w3id.org/ebwv#attestationLegalCategory) | Legal category of this attestation: a non-qualified EAA. SHALL be `EAA` (IR-13). | string | `EAA` |
| `issuer` | [issuer](https://www.w3.org/2018/credentials#issuer) | The Provider: iSHARE, as operator of the Participant Registry, identified by its EUID written as a URN. The entry of the Provider in the WE BUILD List of Trusted Entities refers to the same EUID (IR-03). | string (`urn:euid:…`) | `urn:euid:NLNHR.12345678` |
| `type` | @type | The attestation type. Identifies the credential as an iSHARE Dataspace Participant Credential. | string | *see chapter 5* |
| credential `id` | @id | Unique identifier of this credential. | string (`urn:uuid:…`) | `urn:uuid:4f1c8a02-91de-4a61-9a2f-0b7c5d3e1a44` |
| `validFrom` | [validFrom](https://www.w3.org/2018/credentials#validFrom) | Start of the validity period, which is also the time of issuance. | datetime | `2026-10-02T09:00:00Z` |
| `validUntil` | [validUntil](https://www.w3.org/2018/credentials#validUntil) | End of the validity period; not later than the earliest `validUntil` of any item in the credential (IR-05). | datetime | `2027-10-02T09:00:00Z` |
| `status` | [credentialStatus](https://www.w3.org/2018/credentials#credentialStatus) | Reference to the status list in which the revocation status of this credential is published. See chapter 8. | object | *see section 5.1.3* |
| holder key | [RFC 7800] | The public key of the holder to which the credential is bound. See section 7.1. | object | *see section 5.1.1* |

No metadata attribute is selectively disclosable (IR-10).

### 4.2 Optional metadata

Includes `cryptographically_bound_to` where section 7.1 records a cryptographic
binding (EW-DM-12-032). Section 7.1 records none, so it is not included.

| Data identifier | Semantic reference | Definition | Data type | Example value |
| --- | --- | --- | --- | --- |
| N/A | N/A | N/A | N/A | N/A |

### 4.3 Conditional metadata

No conditional metadata is defined for this attestation type.

| Data identifier | Semantic reference | Definition | Condition | Data type | Example value |
| --- | --- | --- | --- | --- | --- |
| N/A | N/A | N/A | N/A | N/A | N/A |

### 4.4 Code lists

Controlled vocabularies, enumerations and value sets needed to interpret attributes
consistently. Reference an external vocabulary wherever one exists rather than
defining a local list.

**`dataspaces[].id`** identifies the DSI or data space the membership is for. All credentials
issued for one data space carry the same value.

| Field | Allowed values or vocabulary | Meaning | Source | Extensible |
| --- | --- | --- | --- | --- |
| `dataspaces[].id` | `https://www.djustconnect.be/` | DjustConnect, operated by ILVO, Belgium. | WE BUILD SC2 use case | yes, by registration of the data space in the Participant Registry |
| `dataspaces[].id` | `https://www.dads.si/` | DADS, operated by ITC, Slovenia (illustrative URL). | WE BUILD SC2 use case | yes, by registration of the data space in the Participant Registry |
| `dataspaces[].id` | `https://www.tritom.fi/` | Tritom, operated by Dataspace Europe Oy, Finland (illustrative URL). | WE BUILD SC2 use case | yes, by registration of the data space in the Participant Registry |
| `dataspaces[].id` | `https://agri-x.eu/` | The Agri-X data space (illustrative URL). | WE BUILD SC2 use case | yes, by registration of the data space in the Participant Registry |

**`dataspaces[].roles[].type`** is defined by the Agri-X rulebook, with the role IRIs of the
European Business Wallet Vocabulary used in the MVP.

| Field | Allowed values or vocabulary | Meaning | Source | Extensible |
| --- | --- | --- | --- | --- |
| `roles[].type` | `https://w3id.org/ebwv#DataRightsHolder` | The farmer. Owns the rights to the data. | [European Business Wallet Vocabulary v0.1] | yes, an absolute IRI in the namespace of the data space or of the vocabulary |
| `roles[].type` | `https://w3id.org/ebwv#DataProvider` | Shares data, for example via an API. | [European Business Wallet Vocabulary v0.1] | yes, as above |
| `roles[].type` | `https://w3id.org/ebwv#DataConsumer` | Uses data. | [European Business Wallet Vocabulary v0.1] | yes, as above |
| `roles[].type` | `https://w3id.org/ebwv#Operator` | Provides services such as identity, consent or logging. | [European Business Wallet Vocabulary v0.1] | yes, as above |
| `roles[].type` | `https://w3id.org/ebwv#OnboardingServiceProvider` | Onboards participants into the data space. | [European Business Wallet Vocabulary v0.1] | yes, as above |

**Assurance and adherence values.**

| Field | Allowed values or vocabulary | Meaning | Source | Extensible |
| --- | --- | --- | --- | --- |
| `loa` | `low`, `substantial`, `high`, `not-applicable` | Level of assurance of the role assignment. SC2 assigns `substantial`, the EBW-OID having been verified. | [iSHARE v3 schemas] | no |
| `compliancyVerified` | `yes`, `no`, `not-applicable` | Whether compliance with the requirements of the role was verified. | [iSHARE v3 schemas] | no |
| `legalAdherence` | `yes`, `no`, `not-applicable` | Whether the applicable rulebook was legally adhered to. | [iSHARE v3 schemas] | no |

**Agreement type and legal category.**

| Field | Allowed values or vocabulary | Meaning | Source | Extensible |
| --- | --- | --- | --- | --- |
| `agreements[].type` | An absolute IRI in the namespace of the data space, for example `https://agri-x.eu/rulebook#RulebookAcceptance` | The type of agreement accepted. | The rulebook of the data space | yes, by the data space |
| `attestation_legal_category` | `EAA` | The attestation is a non-qualified EAA. | [SC2 MVP+ attestation description] | no |

### 4.5 Integrity rules

Consistency rules not captured by the schema alone: cross-field dependencies,
temporal consistency, mutual exclusivity, conditional combinations.

| Rule ID | Rule statement | Why it exists | Where enforced | Behaviour on failure |
| --- | --- | --- | --- | --- |
| `IR-01` | **Identity binding at onboarding.** The Issuer SHALL validate at least one authoritative identity attestation presented in the same interaction, the EBW-OID, and the VAT-ID where the DSI requires it, and SHALL take `id` from the EUID in the EBW-OID. | The credential carries no identity of its own, so its subject identifier has to come from a verified identity attestation. | Issuer, in the onboarding flow. | The Issuer SHALL NOT issue the credential. |
| `IR-02` | **Primary identifier for interoperability.** `id` SHALL be the primary identifier used for correlation across DSIs. | One stable identifier lets a further DSI recognise an organisation that was onboarded elsewhere. | Issuer and verifier business rules. | A verifier SHALL NOT correlate the organisation on any other value. |
| `IR-03` | **Issuer authorisation.** `issuer` SHALL carry the EUID of iSHARE, matching its entry in the WE BUILD List of Trusted Entities. Verifiers SHALL validate that the issuer is listed there as an authorised issuer of this attestation type, and that the signing key chains to that listing. | Trust in the credential rests on the listing of its issuer. | Verifier. | The verifier SHALL reject the credential. |
| `IR-04` | **Credential status checking.** Verifiers SHALL check the revocation status before accepting the credential, in the status list referenced by `status`. | A membership can end before the credential expires. | Verifier. | The verifier SHALL NOT accept a revoked credential. |
| `IR-05` | **Validity period enforcement.** `validUntil` of the credential SHALL NOT be later than the earliest `validUntil` of any item it contains. Verifiers SHALL check `validUntil` on the credential and on each item. | A credential must not outlive the membership, role or agreement it attests. | Issuer, at issuance; verifier. | The Issuer SHALL NOT issue with a later date. The verifier SHALL NOT accept an expired credential and SHALL NOT rely on an item outside its validity period. |
| `IR-06` | **Reissue on change.** Any change to a claim SHALL result in a reissued credential, and the previous credential SHALL be revoked. Only active claims are included. A change to one membership does not affect the other membership credentials of the organisation. | Claims are signed and cannot be changed in place; separate credentials keep the memberships independent. | Issuer. | The Issuer SHALL revoke the superseded credential; verifiers detect it through IR-04. |
| `IR-07` | **Rulebook acceptance.** In the `dataspaces` entry, the agreement recording the acceptance of the rulebook SHALL carry a `verificationHash` equal to the SHA-256 of the rulebook version given in `rulebook.version`, and a `validFrom` no later than the time of issuance. The entry SHALL carry the `rulebook` with its `name`, `version` and `url`. | Binds the acceptance to one exact version of the rulebook, and prevents an acceptance dated after issuance. | Issuer, at issuance; verifier business validation. | The Issuer SHALL NOT issue the credential. The verifier SHALL treat the acceptance as not proven. |
| `IR-08` | **Related resources.** Verifiers SHOULD compare any rulebook they retrieve with the `verificationHash` of the agreement. | Lets a verifier confirm that the rulebook it reads is the version that was accepted. | Verifier. | The verifier SHOULD treat the acceptance as not proven for the document retrieved. |
| `IR-09` | **Identity cross-check.** The credential SHALL be presented together with the EBW-OID. The verifier SHALL check that `id` carries the EUID of the EBW-OID. | The credential carries no identity; the EBW-OID proves who the holder is. | Verifier. | The verifier SHALL refuse the presentation when the two differ. |
| `IR-10` | **Claims always disclosed.** The Issuer SHALL keep outside disclosures: `issuer`, `type`, the validity, `status`, `attestation_legal_category`, `id`, and the `id`, `legalAdherence`, `rulebook` and validity of the `dataspaces` entry. Each role and each agreement is disclosable at the choice of the holder. | A verifier cannot process or validate the credential without these; roles and agreements are disclosed only as needed. | Issuer. | The Issuer SHALL NOT issue the credential otherwise. |
| `IR-11` | **Status management.** In MVP+ each credential SHALL be issued as an SD-JWT VC and SHALL be managed through an IETF Token Status List, referenced by `status`. The Issuer is responsible for managing the status of each credential in accordance with its lifecycle and the applicable revocation policy. | One encoding and one status mechanism per credential. | Issuer. | Not applicable; an obligation on the Issuer. |
| `IR-12` | **Onboarding party.** Each role and each agreement SHALL carry in `registrarId` the identifier of the DSI through whose onboarding it was registered. | Records which DSI admitted the organisation and is accountable for the admission. | Issuer. | The Issuer SHALL NOT issue the credential. |
| `IR-13` | **Legal category.** `attestation_legal_category` SHALL carry the value `EAA` and SHALL always be disclosed. | Section 4.1. | Issuer. | The Issuer SHALL NOT issue the credential otherwise. |

On IR-07: each DSI is responsible for the publication, versioning and identification of its own
rulebook, including the corresponding document hash. For the purposes of the pilot, the
participating DSIs are jointly responsible for agreeing the applicable version and corresponding
hash of the common Agri-X rulebook. iSHARE records the rulebook name, version and URL of each data
space in the Participant Registry.

## 5 Formats

This chapter identifies the formats in which this attestation is issued. The
encoding detail lives in the schema artefacts referenced in section 3.1, and the
rules for using each format are in chapters 7 and 9.

| Format | Supported | Identifier | Specification | Notes |
| --- | --- | --- | --- | --- |
| ISO/IEC 18013-5 mdoc | no | | [ISO/IEC 18013-5] | Not defined; proximity presentation is not in scope (EW-DM-12-003), see section 5.2 |
| SD-JWT VC | yes | `vct` `https://schemas.ishare.eu/vct/v3/dataspace-participant` | [SD-JWT VC], [HAIP] | SHALL follow the HAIP profile (EW-DM-12-002); the format issued in MVP+, see section 5.1 |
| W3C VCDM | no | | [W3C VCDM v2.0] | Not issued in this version; a next step after MVP+, see section 5.3 |

A PID SHALL be issued in both the ISO/IEC 18013-5 and SD-JWT VC formats. For other
attestation types, at least one format SHALL be marked as supported. Identifiers
SHALL be unique to this attestation type (EW-DM-12-006).

One format is supported. A Provider SHALL issue the attestation as an SD-JWT VC.

### 5.1 SD-JWT VC-based encoding

Attestations SHALL comply with the 'SD-JWT VCs' profile specified in [HAIP] (ARB_01b), and with the
WE BUILD conformance specifications for issuance, presentation and status, [WE BUILD CS-001],
[WE BUILD CS-002] and [WE BUILD CS-010].

**Verifiable Credential Type (`vct`):** `https://schemas.ishare.eu/vct/v3/dataspace-participant`

The issued SD-JWT VC SHALL use the JOSE `typ` header value `dc+sd-jwt` and SHALL be signed with
ES256, on the P-256 curve. The certificate chain of the Provider SHALL be carried in the `x5c`
header. Disclosures SHALL use SHA-256 digests, stated in `_sd_alg`. The holder proves possession of
the key in `cnf` with a Key Binding JWT at presentation.

SD-JWT VC has no `@context`; the attestation type is identified by `vct`. The attributes of the
subject sit at the top level of the payload.

#### 5.1.1 IANA-registered and standard JWT / SD-JWT VC claims

| **Data Identifier** | **Attribute identifier** | **Encoding format** | **Reference / Notes** | **Disclosable** |
| --- | --- | --- | --- | --- |
| `issuer` | `iss` | string (`urn:euid:…`) | The EUID of the Provider, as a URN. | MUST NOT |
| `id` (subject) | `sub` | string (`urn:euid:…`) | The EUID of the organisation, as a URN. | MUST NOT |
| credential `id` | `jti` | string (`urn:uuid:…`) | Unique credential identifier. | MUST NOT |
| `validFrom` | `nbf`, `iat` | NumericDate | `nbf` carries the start of the validity period; `iat` carries the time of issuance. | MUST NOT |
| `validUntil` | `exp` | NumericDate | End of the validity period. | MUST NOT |
| `type` | `vct` | string | SHALL be `https://schemas.ishare.eu/vct/v3/dataspace-participant`. | MUST NOT |
| `status` | `status` | JSON object | Reference to the status list. See section 5.1.3. | MUST NOT |
| holder key | `cnf` | JSON object | The holder key, as `cnf.jwk`. See section 7.1. | MUST NOT |

#### 5.1.2 Private names specific to this attestation type

Claim names are identical to the data identifiers of chapters 3 and 4.

| **Data Identifier** | **Attribute identifier** | **Encoding format** | **Reference / Notes** | **Optionality** | **Disclosable** |
| --- | --- | --- | --- | --- | --- |
| `attestation_legal_category` | `attestation_legal_category` | string | SHALL be `EAA`. Section 4.1. | M | MUST NOT |
| `dataspaces` | `dataspaces` | array of one JSON object | The membership. Section 3.2.1. | M | MUST NOT |
| `dataspaces[].id` | `dataspaces[].id` | string (URL) | The DSI or Agri-X. Code list 4.4. | M | MUST NOT |
| `dataspaces[].legalAdherence` | `dataspaces[].legalAdherence` | string | Code list 4.4. | M | MUST NOT |
| `dataspaces[].validFrom` | `dataspaces[].validFrom` | string (date-time) | Start of the membership. | M | MUST NOT |
| `dataspaces[].validUntil` | `dataspaces[].validUntil` | string (date-time) | End of the membership, where set. Section 3.4. | C | MUST NOT |
| `dataspaces[].rulebook` | `dataspaces[].rulebook` | JSON object | `id`, `name`, `version`, `url`, and `defUrl` where given. Section 3.2.2. | M | MUST NOT |
| `dataspaces[].roles` | `dataspaces[].roles` | array of JSON objects | One disclosure per role. Section 3.2.3. | M | MUST (per element) |
| `dataspaces[].agreements` | `dataspaces[].agreements` | array of JSON objects | One disclosure per agreement. Section 3.2.4. | M | MUST (per element) |

**Reading the Disclosable column.** `MUST` means the issuer SHALL make the claim selectively
disclosable; `MUST NOT` means the claim SHALL remain in the always-visible signed payload.

#### 5.1.3 Status claim

The attestation is revocable (chapter 8). An SD-JWT VC of this type SHALL include a `status` claim
that references an IETF Token Status List, as specified by [WE BUILD CS-010]:

* `status.status_list.idx` (integer, >= 0): index of this credential in the status list.
* `status.status_list.uri` (string, URI): location of the Status List Token.

The status list carries one status per credential, for revocation. Suspension is not used in MVP+.

```json
{
  "status": {
    "status_list": {
      "idx": 1487,
      "uri": "https://issuer.ishare.example/status-list/2026"
    }
  }
}
```

#### 5.1.4 Example payload

The following non-normative example shows the claim set before SD-JWT processing. It is the Agri-X
membership credential of an organisation onboarded through DjustConnect. The DjustConnect
membership credential of the same organisation has the same structure, with the DjustConnect entry
in `dataspaces`. All values, including the EUIDs and the URLs, are illustrative.

```json
{
  "iss": "urn:euid:NLNHR.12345678",
  "sub": "urn:euid:BEEBR.0745123456",
  "jti": "urn:uuid:4f1c8a02-91de-4a61-9a2f-0b7c5d3e1a44",
  "iat": 1790931600,
  "nbf": 1790931600,
  "exp": 1822467600,
  "vct": "https://schemas.ishare.eu/vct/v3/dataspace-participant",
  "attestation_legal_category": "EAA",
  "cnf": {
    "jwk": {
      "kty": "EC",
      "crv": "P-256",
      "x": "...",
      "y": "..."
    }
  },
  "status": {
    "status_list": {
      "idx": 1487,
      "uri": "https://issuer.ishare.example/status-list/2026"
    }
  },
  "dataspaces": [
    {
      "id": "https://agri-x.eu/",
      "legalAdherence": "yes",
      "validFrom": "2026-10-02T09:00:00Z",
      "rulebook": {
        "id": "https://agri-x.eu/rulebook/v1.0/index.html",
        "name": "Agri-X Data Space Rulebook",
        "version": "v1.0",
        "url": "https://agri-x.eu/rulebook/v1.0/index.html"
      },
      "roles": [
        {
          "id": "urn:uuid:5b7e1d22-0c4a-4f8b-9e63-2d81a7c0f519",
          "registrarId": "urn:euid:BEEBR.0123456789",
          "type": "https://w3id.org/ebwv#DataRightsHolder",
          "typeName": "Data Rights Holder",
          "loa": "substantial",
          "compliancyVerified": "yes",
          "legalAdherence": "yes",
          "validFrom": "2026-10-02T09:00:00Z",
          "validUntil": "2027-10-02T09:00:00Z"
        }
      ],
      "agreements": [
        {
          "id": "urn:uuid:7d3c9a41-2e85-4b10-a6f2-4c09e8b1d376",
          "registrarId": "urn:euid:BEEBR.0123456789",
          "typeName": "Agri-X Rulebook Acceptance",
          "type": "https://agri-x.eu/rulebook#RulebookAcceptance",
          "title": "Agri-X Data Space Rulebook v1.0",
          "verificationHash": "4e07a3c19b52d8f6e1a09c74b3d2f58e6a1c0b97d48e25f3a6c91b0e7d4f2a83",
          "validFrom": "2026-10-02T08:59:00Z",
          "validUntil": "2027-10-02T09:00:00Z"
        }
      ]
    }
  ]
}
```

In the issued SD-JWT VC each role and each agreement is replaced by the digest of its disclosure,
and `_sd_alg` is added:

```json
{
  "_sd_alg": "sha-256",
  "dataspaces": [
    {
      "id": "https://agri-x.eu/",
      "legalAdherence": "yes",
      "validFrom": "2026-10-02T09:00:00Z",
      "rulebook": {
        "id": "https://agri-x.eu/rulebook/v1.0/index.html",
        "name": "Agri-X Data Space Rulebook",
        "version": "v1.0",
        "url": "https://agri-x.eu/rulebook/v1.0/index.html"
      },
      "roles": [ { "...": "<digest of the role>" } ],
      "agreements": [ { "...": "<digest of the agreement>" } ]
    }
  ]
}
```

The SD-JWT VC JSON Schema and sample payload are published at:

* `data-schemas/sd-jwt/dataspace-participant-sd-jwt.json`
* `data-schemas/sd-jwt/sample-data/dataspace-participant-sd-jwt-sample.json`

### 5.2 ISO/IEC 18013-5-compliant encoding

*Not applicable for this version.* The credential is used in online onboarding flows; no proximity
presentation requirement applies (ARB_02). No ISO/IEC 18013-5 mdoc document type is defined.

### 5.3 W3C Verifiable Credentials Data Model-based encoding

*Not issued in this version.* The iSHARE schema describes the credential in its W3C VCDM form, with
the type `DataspaceParticipantCredential`, and the SD-JWT VC encoding of section 5.1 carries the
same claims. Issuing the W3C VCDM 2.0 (JSON-LD) encoding, secured with an embedded Data Integrity
proof using `ecdsa-sd-2023`, is a next step after MVP+ and is not required by this Rulebook.

Two members of the W3C VCDM form have no counterpart in the SD-JWT VC encoding. `credentialStatus`,
a `BitstringStatusListEntry` for revocation, is expressed as the `status` claim of section 5.1.3.
`relatedResource`, which lists the `@context` documents with their digests, is not carried,
because SD-JWT VC has no `@context`. In the W3C VCDM encoding a verifier SHALL also check the
digest of each `@context` document against `relatedResource`.

## 6 Protocols

This chapter identifies the protocols used to issue and present this attestation.
The substantive issuance rules are in chapter 7 and the presentation rules are in
chapter 9.

### 6.1 Issuance

| Protocol | Supported | Profile or version | Specification | Notes |
| --- | --- | --- | --- | --- |
| OpenID4VCI | yes | [HAIP]; [WE BUILD CS-001] | [OpenID4VCI], [HAIP], [ETSI TS 119 472-3], [CIR 2026/1731] | |

### 6.2 Presentation

| Protocol | Supported | Profile or version | Specification | Notes |
| --- | --- | --- | --- | --- |
| OpenID4VP, remote | yes | [HAIP]; [WE BUILD CS-002] | [OpenID4VP], [HAIP], [ETSI TS 119 472-2], [CIR 2026/1731] | |
| ISO/IEC 18013-5, proximity | no | | [ISO/IEC 18013-5], [ETSI TS 119 472-2], [CIR 2026/1731] | Requires the mdoc format, which is not supported (chapter 5) |

Protocols listed here are those referenced in Topic 6 of Annex 2 of the ARF. This
Rulebook does not profile these protocols beyond what is stated in the table.

## 7 Issuance

### 7.1 Holder Key Binding at Issuance (Wallet Binding)

This is a fundamental security requirement that prevents credential theft and ensures an attestation is bound to a specific wallet. 
*   **What it is:** Where the attestation is device-bound (see table below), the Holder's wallet **MUST** perform a "proof-of-possession" challenge to prove it controls a specific private key. The Attestation Provider then embeds the corresponding public key into the attestation payload before signing it.
*   **Why it matters:** This process creates a permanent, cryptographic link between the attestation and the Holder's wallet. During presentation (as described in Chapter 9), a Relying Party can then challenge the presenting wallet to prove it still controls that same private key. This verification step makes stolen or copied attestation files useless to a thief, as they will not have the required private key.

| Field | Value | Source |
| --- | --- | --- |
| Device-bound | SHALL | EW-DM-12-038 |
| Cryptographically bound to | none | EW-DM-12-032 |
| Relying Party must also verify a PID | not applicable | EW-DM-12-031 |
| Binding subject | legal person | |

The credential is bound to a key of the wallet of the holder, carried in `cnf` and proven with a
Key Binding JWT at presentation. It is not cryptographically bound to another attestation: the link
to the EBW-OID is the EUID, which a Relying Party checks by comparing identifiers (IR-09), so
`cryptographically_bound_to` is not used. The holder is a legal person, so no PID is verified; the
Relying Party verifies the EBW-OID presented with the credential.

### 7.2 Issuance Policy

An Issuance Policy defines the minimum rules, policies, and procedures that any compliant Attestation Provider **SHALL** follow when issuing attestations of this type.

For transparency and to allow Relying Parties to programmatically assess their trust in the attestation, each Attestation Provider **SHALL** publish their terms and conditions, a generic Trust Services Policy, and an EAA Policy (per attestation type) in accordance with **[ETSI TS 119 471]**. These policies must be accepted by the Holder upon receipt of the attestation.

This section references key concepts from **[ETSI TS 119 471]** and **[ETSI TS 119 461]**. The most critical issuance concepts for a rulebook author to understand and specify are explained below:

**1. Core Issuer Obligations**

Any entity acting as an authorized Attestation Provider under this rulebook **SHALL** comply with the following general obligations:

  **Issuance Basis and Timestamping:** The Provider **SHALL** issue the attestation based on information and supporting documentation that is valid and accurate at the exact moment of issuance. A timestamp of issuance (iat in SD-JWT VC) **MUST** be included in each attestation. This enables a Relying Party to not only verify the attestation's temporal validity but also to correctly validate the Attestation Provider's trust status as it was at the moment of issuance (e.g., by checking against a historical Trust List).

*   **Data Currency and Revocation:** The Provider is responsible for the ongoing accuracy of the attested information. The Provider **MUST** immediately revoke the attestation if any change occurs that affects the validity or accuracy of the underlying data.

**2. Identity and Attribute Proofing (as per ETSI TS 119 461)**

This refers to the rigor with which the Attestation Provider verifies the information before issuing the attestation. The level of trust a Relying Party can place in an attestation depends directly on the quality of this proofing process.

*   **Identity Proofing:** This is the process of verifying the identity of the subject. For example, for registered legal entities in a national register, this **MUST** involve verifying its active registration in the respective register.
*   **Attribute Proofing:** This is the process of verifying the specific claims (attributes) being attested. The Provider **MUST** verify the attributes against a designated authentic data source (as defined by the author below).

**3. Architectural Pattern for EAA Provider Trust**

To enable the EAA Provider to implement the basic verification steps described in Chapter 9, the following general issuer obligations apply to all EAA Providers:
* EAA Provider SHALL make the key it signs with verifiable through the trust framework of chapter 10.
* Issuer obligation differ for the different trust mechanisms

**Attestation Chaining (Issuer Component with Access Certificate)**
1.  **Provider Identity Credential:** The EAA Provider **MUST** possess an **Access Certificate** issued by a Qualified Trust Service Provider (QTSP). This certicate already contain a `signing_key` parameter holding the public key the Provider uses to sign the issued EAAs.
2.  **Trust Chaining Mechanism:** The EAA Provider **MUST** include their access certificate in the header of every EAA they issue. This allows a Relying Party to verify the EAA signature using the public key from the embedded access certificate and then verify the access certificate itself against the eIDAS Trusted List.

**Attestation Chaining (EBW with EBWOID)**
1.  **Provider Identity Credential:** The EAA Provider **MUST** possess their own European Business Wallet Owner Identity (EBWOID), issued by a Qualified Trust Service Provider (QTSP). To be authorized to sign and issue other EAAs, this EBWOID **MUST** contain a `signing_key` parameter holding the public key the Provider uses to sign the issued EAAs.
2.  **Trust Chaining Mechanism:** The EAA Provider **MUST** include their own EBWOID (or a reference/chain to it) in the header of every EAA they issue. This allows a Relying Party to verify the EAA signature using the public key from the embedded EBWOID, and then verify the EBWOID itself against the eIDAS Trusted List.

**QSEAL**
[to be described]

**to be defined according to ADR#336**
[to be described]

**4. Batch Issuance (Protocol Optimization)**

This is a technical efficiency and privacy feature defined in the underlying OpenID4VCI protocols.

*   **What it is:** A technical capability allowing a Wallet to request, and an Attestation Provider to issue, multiple credentials simultaneously in a single API interaction, rather than requiring separate network connections for each credential.
*   **Application to this Rulebook:** For unique, long-lived business attestations, batch issuance is typically **Optional** or **Not Applicable**, as these credentials do not require multi-copy anonymity and are issued on a one-off basis.

Parameters for this attestation type:

* **Authorized Authentic Sources.** The membership, its roles, its agreements and the rulebook
  accepted SHALL be taken from the iSHARE Participant Registry, as registered by the DSI through
  whose onboarding the organisation was admitted. `id` SHALL be taken from the EUID in the EBW-OID
  the organisation presents at onboarding (IR-01).
* **Attestation Lifecycle.** The maximum validity period is 12 months from `validFrom`, and never
  beyond the earliest `validUntil` of any item in the credential (IR-05). Where the membership
  continues, the Provider renews it by issuing a new credential; see section 7.3.
* **Batch Issuance Designation.** Batch issuance is not permitted for this attestation type.
* **Attestation-Specific Obligations.**

- issue one credential per membership, with exactly one entry in `dataspaces` (section 3.1);
- issue in the SD-JWT VC format (chapter 5);
- apply the selective disclosure rules stated per attribute (sections 3.2 to 3.4, and IR-10);
- satisfy the integrity rules of section 4.5, in particular IR-01, IR-05, IR-07 and IR-12;
- issue only for a data space registered in the Participant Registry (section 4.4);
- publish revocation status (chapter 8).

**Deviation.** The architectural patterns for EAA Provider trust above are not adopted as written.
The Provider carries its certificate chain in the header of every attestation, as in the first
pattern, but the chain is resolved against the WE BUILD List of Trusted Entities rather than
against an eIDAS Trusted List, as described in section 10.1. Attestation chaining through the
EBWOID of the Provider is not used. The deviation is recorded for the rulebook quality assurance
group.

### 7.3 Lifecycle management

- **Validity period.** At most 12 months from `validFrom`, and never beyond the earliest
  `validUntil` of any item in the credential (section 7.2).
- **Reissuance and renewal.** Each membership has its own credential and its own lifecycle. Any
  change to a claim, including a change of roles, requires reissuance of that credential and
  revocation of the previous one (IR-06). The other membership credentials of the organisation are
  not affected. A continuing membership is renewed by issuing a new credential before the current
  one expires.
- **Update or correction.** When the underlying facts change, the Provider reissues the credential
  and revokes the superseded one, as described in chapter 8.

### 7.4 Embedded disclosure policy

| Field | Value |
| --- | --- |
| Policy present | no |
| Common policy applied | none |
| Encoding | pending upstream specification |

Embedded disclosure policies are defined in CIR (EU) 2024/2979 and in Topic 43 of
Annex 2 of the ARF. No standardised encoding exists in ISO/IEC 18013-5, SD-JWT VC,
OpenID4VCI or OpenID4VP at the time of writing. This Rulebook declares which policy
applies and does not specify a local encoding.

## 8 Revocation

This chapter states whether attestations of this type are revocable, and if so how
revocation status is published and how a Relying Party checks it.

Attestations of this type are revocable. Revocation status is published using
Attestation Status Lists, as specified in the
relevant Technical Specification issued by the Commission. Relying Parties and
other entities can retrieve the relevant lists at the status list endpoint of the Provider. The full
location relevant to an individual attestation is included in that attestation.

The status list is an IETF Token Status List [Token Status List], as profiled by [WE BUILD CS-010], and is referenced
from the `status` claim (section 5.1.3). iSHARE maintains and publishes the status lists. Only
revocation is used; suspension is not used in MVP+.

- **Who may request revocation.** The DSI recorded as registrar decides when a membership it
  registered ends; iSHARE then revokes the credential. In the absence of an operational Agri-X
  governing body, each DSI defines and maintains the revocation policy for the memberships it
  registers, in accordance with its applicable rulebook and the arrangements agreed for the pilot.
- **Grounds.** In addition to any grounds imposed by regulation: the membership of the DSI or of
  Agri-X ends; any change to a claim, which requires reissuance and revocation of the previous
  credential (IR-06).
- **Time from trigger to status update.** Immediate: the Provider updates the status list as soon
  as the trigger event occurs (section 7.2, Data Currency and Revocation).

## 9 Request, Presentation and Verification

To verify and validate a received presentation of an attestation of this type,
the following steps SHALL be performed:

1.  **Cryptographic Integrity Verification (Tamper Proof):**
    The Verifier **MUST** verify that the received attestation data has not been altered or tampered with since its issuance. The wallet shall validate the digital signature over the attestation using a trusted public key (trust anchor) obtained according to the framework detailed in Chapter 10.
2.  **Issuer Authentication and Trust Evaluation:**
     The Verifier **MUST** verify the identity and regulatory standing of the Attestation Provider. The Verifier **MUST** verify that an organization included in the EBWOID Provider trust list or another trust anchor (e.g. Qualified Trust Service Provider (QTSP) for EAAs or the designated national Supervisory Body for other attestation), has confirmed that the attestation issuer owned the public key corresponding to the private key used to sign the verified attestation at the time of issuance.
3.  **Temporal Validity Verification:**
     The Verifier **MUST** verify that the attestation is within its stated validity window. An attestation that has not yet taken effect or has already expired **SHALL NOT** be accepted, regardless of any other successful checks.
4.  **Revocation Status Verification:**
   The Verifier **MUST** verify the real-time revocation status of the received attestation as described in Chapter 8, unless:
    *   The attestation is explicitly defined as short-lived; or
    *   The remaining lifetime of the attestation is below the designated revocation time threshold.
5.  **Holder Wallet and Device Binding Verification:**
Where the attestation is device-bound according to section 7.1, the Verifier **MUST** verify the Holder's presentation signature and the presentation's binding to achieve two critical security checks:
    *   Ensure that the presenter has not submitted a copied or replayed attestation 
    *   Validate that the presented attestation was issued to this exact presenting wallet instance.

### 9.1 Relying Party Role (RP Instance - EUDI Wallet)

The credential is held by organisations, legal persons, in a European Business Wallet.
Presentation from an EUDI Wallet to a Relying Party Instance is not in scope; the applicable role
is the EBW role of section 9.2.

### 9.2 EBW Relying Party Role (EBW Wallet - EBW Wallet)

Following the principle of mutual identification the verification in the **European Business Wallet (EBW)** ecosystem is designed as a mutual cryptographic process. Unlike traditional consumer wallet flows, EBW transactions must satisfy high-assurance, machine-to-machine (M2M) environments. Verification of EAAs is executed under two distinct conditions:

1.  **Relying Party Role:** When an EBW Owner receives a presented attestation from a Holder and must verify its cryptographic claims before providing a service or executing a transaction.
2.  **Holder Role:** When an EBW Holder receives an incoming Presentation Request and must verify the identity and system integrity of the requesting Relying Party before releasing confidential, non-public attestation data.

The system performs these verification steps to achieve three core business and regulatory objectives:
*   **Trust Augmentation:** Establishing the absolute cryptographic authenticity of exchanged data and validating the identity of the participating legal entities.
*   **Liability Allocation:** Fulfilling statutory due diligence to minimize operational risk and programmatically shift liability to the responsible party (Issuer or Holder).
*   **Data Protection:** Safeguarding highly confidential corporate data (e.g., ultimate beneficial ownership, control structures) stored in the EBW against unauthorized harvest or access.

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

#### 9.2.2 Holder and Relying Party obligation during verification

To protect the Holder and Relying Party from processing fraudulent, tampered, or stolen attestations, they  **MUST** programmatically execute the following five verification steps on all received attestations. Holder and Relying Party performing the verification steps are called Verifier within the rest of this chapter. The Verifier can perform the steps only if the EBW supports the verification steps, therefore the EBW Wallet Provider **MUST** support the following verification steps with their EBW:

##### 9.2.2.1 Impact of Cryptographic Verification on Holder Liability
The mandatory validation of incoming requests protects the Holder when operating in high-security, backend-to-backend environments:

*   **Establishes Non-Repudiation (Defense Against Dispute):** By validating the signature of the Request Object against the public key attested inside the Relying Party's EBWOID, the Relying Party cannot later deny having initiated the transaction or requested the data. This protects the Holder from legal claims that they disclosed confidential business secrets without a valid, authorized request.
*   **Protects Against Impersonation (Defense Against Data Breaches):** It cryptographically proves the request did not originate from a malicious actor who simply spoofed the Relying Party's public `client_id` or metadata. Because the transaction requires a signature generated by the private key securely held within the Relying Party's hardware wallet, the Holder is guaranteed they are communicating with the actual legal entity identified in the EBWOID.
*   **Fulfills Statutory Due Diligence (Safe Harbor under GDPR):** Under data protection regulations, a corporate Holder has a legal duty to protect its confidential operational data. Executing these mandatory checks before releasing any data payload safe-harbors the Holder from charges of negligence or unauthorized data disclosure.

##### 9.2.2.2 Impact of Cryptographic Verification on Relying Party Liability

The execution of the mandatory cryptographic checks defined in this chapter directly determines the legal and liability posture of the Relying Party (RP). Under the European Business Wallet framework and eIDAS, performing these verifications shifts liability and protects the RP from negligence claims:

| Verification Check | Cryptographic Fact | Impact on Relying Party Liability |
| :--- | :--- | :--- |
| **Integrity & Issuer Auth (Steps 1 & 2)** | Proves data has not been modified; validates the cryptographic identity of the issuer. | **Transfers Data-Accuracy Liability to Issuer.** The RP is legally protected against errors or falsehoods in the received data. Liability shifts to the Attestation Provider under eIDAS2 or their published terms. |
| **Temporal & Revocation (Steps 3 & 4)** | Proves the credential was actively valid and unrevoked at the exact moment of the transaction. | **Protects Against Fraud Claims.** Safe-harbors the RP from claims arising from the use of credentials that were valid in the past but have since expired or been revoked. |
| **Device Binding & Presentation Signature (Step 5)** | Proves the holder has possession of the private key associated with the credential and actively authorized this specific session. | **Protects Against Identity Theft & Establishes Safe Harbor.** Explained in detail below. |

**Defense Against Identity Theft (Shifts Burden of Proof)**
By verifying the device binding (e.g., via the Key Binding JWT, matching `nonce` and `aud`), the RP proves that the presenter has real-time, hardware-backed control over the private key associated with the credential.

If a malicious actor steals a copy of another company's EBWOID file, they **cannot** generate a valid binding signature without access to that specific wallet's private key. By verifying this binding, the RP completely protects itself from claims of *"failing to prevent obvious credential-sharing or identity theft,"* shifting the burden of proof entirely to the claimant.

**Safe Harbor for Data Access and Key Compromise**
Under GDPR and eIDAS, if an RP discloses confidential data or executes a transaction based on a credential where device binding was fully and correctly verified, it is legally deemed to have fulfilled its due diligence. If it is later discovered that the Holder's private key was compromised at the time of the transaction, the liability shifts away from the RP to:
*   The **Holder**, for failing to adequately secure and protect their private key/hardware device.
*   The **Issuer**, if they were notified of the key compromise but failed to add the credential to their revocation list in a timely manner.

**Eliminates Sole Negligence under eIDAS (Art 12a / 12b)**
Under eIDAS Article 12a and 12b, a Relying Party has a duty of care to validate credentials. If an RP fails to verify the presentation signature and the corresponding trust chains, they are considered to have accepted an unauthenticated payload. In the event of a security breach or fraudulent transaction, the RP can be held **solely liable** due to technical negligence.

Obligations specific to this attestation type:

* **Presentation together with the EBW-OID.** The credential SHALL be presented together with the
  EBW-OID. The Relying Party SHALL check that `id` carries the EUID of the EBW-OID and SHALL refuse
  the presentation when the two differ (IR-09).
* **Issuer authorisation.** The Relying Party SHALL validate that the issuer is listed in the
  WE BUILD List of Trusted Entities as an authorised issuer of this attestation type (IR-03 and
  chapter 10).
* **Status and validity.** The Relying Party SHALL check the revocation status (IR-04 and
  chapter 8), and the validity period of the credential and of each item it contains (IR-05).
* **Rulebook acceptance.** Where acceptance of a specific rulebook version matters, the Relying
  Party MAY compare `rulebook.version` and the `verificationHash` of the agreement with the rulebook
  it expects, and SHOULD compare any rulebook it retrieves with that hash (IR-08).
* **Data minimisation.** The Relying Party SHALL request only the roles and agreements it needs.
  The holder can present them one by one (section 3.2).

**Use in this pilot.** In the WE BUILD SC2 MVP+ scenario an organisation that already holds an
Agri-X membership credential presents it, together with its EBW-OID, when it onboards at a further
DSI or at a data space outside Agri-X. Where the current Agri-X rulebook has been accepted, only
the requirements specific to that data space are requested. Use of the credential in data-sharing
transactions is out of scope for this pilot and is not specified by this Rulebook.

### 9.3 Presentation modes

Remote presentation is in scope, through OpenID4VP. Proximity presentation is not in scope,
consistent with chapter 5, which records the mdoc encoding as not supported.

### 9.4 Transactional data

No transactional data as defined in Topic 20 of Annex 2 of the ARF is associated
with this attestation type.

## 10 Trust Framework

The trust anchor for this attestation is obtained as described in the branch below
that corresponds to its legal category. The trust anchor location applies in either
case.

**Non-qualified EAA (including S-EAA)**

### 10.1 Relying Party Role (RP Instance - EUDI Wallet)

The trust anchor is not obtained from a Trusted List of qualified trust service
providers. It is obtained as follows: the Provider carries its certificate chain in the `x5c`
header of the attestation, and the chain is validated against the entry of the Provider in the
WE BUILD List of Trusted Entities.
Authorisation of the Provider to issue this attestation type is then verified by
that same entry, which lists iSHARE as an authorised issuer of this attestation type (IR-03).

A Wallet Unit MAY verify Provider authorisation using the mechanism described in
ISSU_34 of Topic 10 of Annex 2 of the ARF.

### 10.2 EBW Relying Party Role (EBW Wallet - EBW Wallet)

#### 10.2.1 Attestation Chaining

**Deviation.** The template's fixed text for this section requires the EAA Provider to embed its
own EBWOID in the header of every issued EAA, and the Relying Party to take the `signing_key` of
that EBWOID as the trust anchor. This Rulebook does not use attestation chaining: the issuer key is
resolved as in section 10.1, for the EBW role as well. The deviation is recorded for the rulebook
quality assurance group; the fixed text is therefore not reproduced here.

#### 10.2.2 QSEAL

Not yet described by the template. Not used by this Rulebook.

#### 10.2.3 To be defined according to ADR#336

Not yet described by the template. Not used by this Rulebook.

**Trust anchor location**

The attribute or metadata carrying the trust anchor location contains at least the
URL at which a machine-readable version can be found or looked up. For a QEAA this
location refers to the trust anchor (EW-DM-12-023). For a PuB-EAA it refers to the
qualified certificate that signed the attestation (EW-DM-12-023). For a
non-qualified EAA the location and its meaning are as described above
(EW-DM-12-024, EW-DM-12-030).

This attestation carries no trust anchor URL of its own. The certificate chain of the Provider is
carried in the `x5c` header, and `issuer` carries the EUID of the Provider (section 4.1); both are
resolved against the WE BUILD List of Trusted Entities, whose location is published by the WE BUILD
trust infrastructure.

**Deployment profile**

- **Distribution of Provider trust anchors.** Through the WE BUILD List of Trusted Entities,
  maintained by the WE BUILD trust infrastructure. iSHARE is listed there as an authorised issuer
  of this attestation type.
- **Lookup.** A Relying Party validates the certificate chain in the `x5c` header against the
  entry of the Provider in the List of Trusted Entities, and checks that the EUID in `issuer` is
  the one that entry refers to. No caching or update policy is defined in this version.
- **Verifying authenticity.** A Relying Party verifies the signature against the Provider's key,
  then that the Provider is listed as an authorised issuer of this attestation type, then the
  validity period of the credential and of each item, then the revocation status (chapter 8), then
  the Key Binding JWT, and finally that `id` carries the EUID of the EBW-OID presented with the
  credential (IR-09).
- **Authenticating the Relying Party.** A Wallet Unit authenticates the Relying Party as specified
  by [WE BUILD CS-002]. This Rulebook adds no steps.
- **Consortium-specific dependencies.** The iSHARE version 3 schemas, <https://schemas.ishare.eu/v3/>;
  the role IRIs of the European Business Wallet Vocabulary; the WE BUILD conformance specifications
  [WE BUILD CS-001], [WE BUILD CS-002] and [WE BUILD CS-010].
- **Worked example.** The illustrative credential in section 5.1.4.

**Trust and accountability.** Trust rests on two layers. Infrastructure trust is anchored in the
WE BUILD trust infrastructure, as described above. Data space governance trust, that is rulebook
design, admission and enforcement by a governing body of the data space, exists in the background
and is out of scope for this pilot. For the purposes of the MVP+ pilot, an Agri-X membership
credential represents iSHARE's attestation, on registration by the onboarding DSI, that the
organisation has fulfilled the agreed pilot onboarding requirements and accepted the common Agri-X
rulebook. It does not constitute independently governed data space membership standing: the formal
admission, governance, enforcement and withdrawal of data space membership by a Data Space
Governance Authority remain outside the scope of this pilot.

**Dependencies.** This version depends on the following, each with its owner.

| # | Dependency | Owner |
| --- | --- | --- |
| 1 | Adoption by iSHARE of the `vct` identifier of the SD-JWT VC encoding and publication of its Type Metadata | iSHARE |
| 2 | Registration of the `vct` identifier of the SD-JWT VC encoding in the WE BUILD Credential Catalogue | SC2 |
| 3 | Registration of Agri-X and the three DSIs as data spaces in the iSHARE Participant Registry, each with the name, version and URL of its rulebook | iSHARE, DSIs |
| 4 | Recording of the onboarding DSI as registrar of the roles and agreements it registers | iSHARE |

## 11 References

| Reference | Details |
| --- | --- |
| [ARF] | EUDI Wallet Architecture and Reference Framework, version 3.0.0 |
| [CIR 2024/2977] | Commission Implementing Regulation (EU) 2024/2977, PID and EAA |
| [CIR 2024/2979] | Commission Implementing Regulation (EU) 2024/2979, integrity and core functionality |
| [CIR 2026/1731] | Commission Implementing Regulation (EU) 2026/1731, as regards applicable standards and specifications |
| [ETSI TS 119 461] | Policy and security requirements for trust service components providing identity proofing of trust service subjects |
| [ETSI TS 119 471] | Policy and security requirements for EAA service providers |
| [ETSI TS 119 472-1] | Profiles for Electronic Attestations of Attributes; Part 1 - General requirements |
| [ETSI TS 119 472-2] | Profiles for Electronic Attestations of Attributes; Part 2 - Profiles for EAA/PID Presentations to Relying Party |
| [ETSI TS 119 472-3] | Profiles for Electronic Attestations of Attributes; Part 3 - Profiles for issuance of EAA or PID |
| [ETSI TS 119 478] | Specification of interfaces related to Authentic Sources |
| [European Business Wallet Vocabulary v0.1] | WE BUILD Semantics work group, European Business Wallet Vocabulary, version 0.1 |
| [HAIP] | OpenID4VC High Assurance Interoperability Profile |
| [iSHARE v3 schemas] | iSHARE Verifiable Credential Schemas, version 3. Available: <https://schemas.ishare.eu/v3/>. Dataspace Participant Credential: <https://schemas.ishare.eu/v3/dataspace-participant/schema.json> |
| [ISO/IEC 18013-5] | Personal identification, ISO-compliant driving licence, Part 5, 2021 |
| [OpenID4VCI] | OpenID for Verifiable Credential Issuance |
| [OpenID4VP] | OpenID for Verifiable Presentations |
| [Regulation] | Regulation (EU) 2024/1183 amending Regulation (EU) No 910/2014 |
| [RFC 2119] | Key words for use in RFCs to Indicate Requirement Levels |
| [RFC 7800] | Proof-of-Possession Key Semantics for JSON Web Tokens (JWTs) |
| [SC2 MVP+ attestation description] | WE BUILD SC2, MVP+ attestation description, Data Space Membership Credential, version 1.1, 9 December 2026 |
| [SD-JWT VC] | SD-JWT-based Verifiable Credentials |
| [Token Status List] | IETF, Token Status List (TSL), draft-ietf-oauth-status-list-20 |
| [W3C VCDM v2.0] | Verifiable Credentials Data Model v2.0 |
| [WE BUILD CS-001] | WE BUILD Conformance Specification: Credential Issuance, version 1.6, 1 December 2026 |
| [WE BUILD CS-002] | WE BUILD Conformance Specification: Credential Presentation, version 1.3, 5 November 2026 |
| [WE BUILD CS-010] | WE BUILD Pre-flight Conformance Specification CS-010: Attestation Revocation Mechanism, version 1.1, pre-flight draft, 1 October 2026 |
