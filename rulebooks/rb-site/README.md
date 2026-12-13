# Attestation Rulebook for attestations of type Site

Category: S-EAA

* **Author(s):**
  * [Dominic Hurni, SBB]
  * [Werner Folkendt, Robert Bosch GmbH]
* **Reviewer(s):**
  * [Florin Coptil, Robert Bosch GmbH]
* **Contact:**
  * [Dominic Hurni](mailto:dominic.hurni@sbb.ch) *
  * [Werner Folkendt](mailto:werner.folkendt@de.bosch.com) *
* **Sources:**
  * [Powerpoint](https://portal.webuildconsortium.eu/group/3/files/6256/collabora-online/edit/3001)
  * [Excel](https://portal.webuildconsortium.eu/group/3/files/5757/collabora-online/edit/2384)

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
- [6 Protocols](#6-protocols)
  * [6.1 Issuance](#61-issuance)
  * [6.2 Presentation](#62-presentation)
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
- [11 References](#11-references)


## 1 Introduction
This attestation addresses the following question:

**Where does the responsible economic operator operate his business, and what unique
identifiers are associated to a site?**

The Site Attestation provides a standardized, verifiable digital representation of a specific
physical location (site) operated by an economic operator. It enables structured exchange of
site-level data for use in KYS (Know Your Supplier), KYC (Know Your Customer), supply chain
mapping, compliance verification, and regulatory audit processes.

A site is defined as an operational business element conducted by a specific economic operator
entity at a specific physical location. An economic operator is a role of a European Business
Wallet Owner (EBW owner).

The Site Attestation is **NOT** designed to provide Economic Operator specific data such as
NACE code, tax information, nor attestations regarding the operating Economic Operator. These
data are provided by EBW owner attestations like EUCC, EBWOID, and others. The site
attestation **MUST** be linked to the economic operator by providing at least one unique
identifier associated to the Economic Operator.

Transparency in supply chain requires clarity about location and operation of an economic
operator's sites, for example to define incoterms, track products, or calculate CO2eq emissions.

Examples:
- A legal entity delivers goods to 10 other companies and operates from a hired site.
- A legal entity operates in 100 manufacturing sites and has to declare from which site the
  product is delivered.

The added value for a company to have "site" as an attestation is to automate contracting
processes in offering, delivering, creating digital product passports and reporting, customs and
other authorities.

Economic Operator attestations (like EUCC, LEI, DUNS legal entity, ...) help to answer
KYC/KYS questions like:
- Who signs the contract?
- Who bears liability?
- Corporate hierarchy?

The Site Attestation helps to answer questions like:
- Where does the work get performed?
- Which facility is in scope?
- What operational risk do we have?
- For which establishments do we need which compliance attestations? (e.g., ISO 9000, ...)

Together, they support key KYC/KYS topics:
- Multi-site suppliers
- Site-specific approvals
- Regulatory audits
- Supply-chain mapping

### 1.1 Document scope and purpose

The Site Attestation provides a standardized, verifiable digital representation of a specific
physical location (site) operated by an economic operator. It enables structured exchange of
site-level data for use in KYS (Know Your Supplier), KYC (Know Your Customer), supply chain
mapping, compliance verification, and regulatory audit processes.

The attributes listed in this attestation are required to automate cross-business processes
within supply management.

**Design Decisions**

This Site Attestation Rulebook is based on:
- European Business Wallet (EBW) framework and vocabulary v0.1 for economic operator
  identity linkage
- The Organization Ontology for site naming
- Core Location Vocabulary for address and site identifier structures
- CDDL representation types per [RFC 8610] for attribute encoding
- International Code Designator (ICD) 0243 for BPNL/BPNS identifiers as used in Catena-X
- Support for multiple site and economic operator identifier schemes (EUID, LEI, DUNS,
  EORI, VAT ID, BPNL, GLN, SIREN, BPNS, SIRET)

> **Note:** EUID is only available and mandatory for legal entities within the EU. Legal entities
> outside the EU, for which the EUCC is not available, can use the DUNS Legal Entity, LEI Legal
> Entity, or GLN Legal Entity attestation.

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

*Additional terminology specific to this attestation:*

| **Term** | **Description** |
| --- | --- |
| Site | An operational business element conducted by a specific economic operator entity at a specific physical location |
| Economic Operator | A role of a European Business Wallet (EBW) owner, the legal entity that operates one or more sites |
| EBW | European Business Wallet, the digital wallet used by legal entities to hold and present verifiable attestations |
| EUCC | EU Company Certificate, attestation establishing the legal existence and identity of a legal entity within the EU |
| EUID | European Unique Identifier, the unique identifier assigned to legal entities registered within the EU per Directive (EU) 2017/1132; preferred main ID for economic operators within the EU |
| LEI | Legal Entity Identifier, a 20-character alphanumeric code per ISO 17442 |
| DUNS | Data Universal Numbering System, Dun & Bradstreet company identifier |
| EORI | Economic Operators Registration and Identification number, EU customs identifier |
| BPNL | Business Partner Number Legal entity, Catena-X identifier per ICD 0243 |
| BPNS | Business Partner Number Site, Catena-X site-level identifier per ICD 0243 |
| GLN | Global Location Number, a GS1 identifier for legal entities and locations |
| SIREN | Système d'Identification du Répertoire des ENtreprises, French company identifier |
| SIRET | Système d'Identification du Répertoire des ETablissements, French site-level identifier |
| site_main_id | A globally unique identifier created by the Economic Operator using his EBW; generated as a UUID and stable throughout the lifecycle of the site |
| KYC | Know Your Customer, due diligence process for verifying customer identity and assessing risk in financial relationships |
| KYS | Know Your Supplier, due diligence process for verifying supplier credentials, integrity, and risk exposure |
| EAA | Electronic Attestation of Attributes, as defined under eIDAS 2.0 |
| RFC 8610 | Concise Data Definition Language (CDDL) for encoding data structures |
| Core Location Vocabulary | W3C vocabulary for representing addresses and location data in a structured, interoperable format |

## 2 Compliance

### 2.1 Compliance statement

This Rulebook complies with the applicable requirements of Topic 12, Attestation
Rulebooks, in Annex 2 of the Architecture and Reference Framework, version 3.0.0. It
uses the terminology of Annex 1 of the ARF.

### 2.2 Regulatory basis

This attestation is not a qualified electronic attestation of attributes. The data
described in Annex V points b, c and e of Regulation (EU) 2024/1183 is addressed as
required by EW-DM-12-018 and as recommended by EW-DM-12-020 and EW-DM-12-022. Where a
recommendation is not followed, the reason is stated below.

Where the attestation is issued as a qualified electronic attestation of attributes,
the trust model of chapter 10 applies in its qualified form and the legal category
recorded in section 4.1 changes accordingly.

### 2.3 Traceability

Every applicable requirement mapped to the section that satisfies it. Requirements
marked not applicable carry a stated reason.

| Requirement | Legacy ID | Applies | Satisfied in section | Note |
| --- | --- | --- | --- | --- |
| EW-DM-12-001 | ARB_01a | yes | 5 | W3C VCDM permitted for this category; no encoding defined in this version |
| EW-DM-12-002 | ARB_01b | yes | 5.1 | SD-JWT VC following the HAIP profile |
| EW-DM-12-003 | ARB_02 | no |  | Proximity presentation is not in scope; mdoc is out of scope per section 5.2 |
| EW-DM-12-005 | ARB_04 | no |  | No W3C VCDM encoding is defined in this version |
| EW-DM-12-006 | ARB_05 | yes | 5.1 | Unique vct for this attestation type |
| EW-DM-12-007 | ARB_06 | yes | 3 | Attributes defined independently of encoding |
| EW-DM-12-008 | ARB_06a | no |  | No mdoc encoding is defined in this version |
| EW-DM-12-009 | ARB_06b | yes | 5.1 | SD-JWT VC claim naming |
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
| EW-DM-12-034 | ARB_30 | yes | 5.1 | Selective disclosure stated per claim |
| EW-DM-12-035 | ARB_31 | no |  | No Claim Selective Disclosure Metadata document is used |
| EW-DM-12-038 | ARB_34 | yes | 7.1 | Device binding |

## 3 Attestation attributes

The Site Attestation provides a standardized, verifiable digital representation of a specific physical location (site) operated by an economic operator. It captures the essential attributes required to uniquely identify a site, link it to its operating economic operator, and support cross-business processes within supply chain management and compliance verification.

Attributes are defined here in an encoding-independent manner (EW-DM-12-007). The
encoding of each attribute is given in chapter 5.

### 3.1 Introduction

The data model for the Site Attestation is structured as follows:

**Data Model:**
[Economic Operator] ---operates--- [Site] [1 - 1 ]
```
├─ name (string), mandatory
├─ identifier (uuid), mandatory
├─ additional_identifiers - optional 
│   ├─ gln (str) (O)                          // Global Location Number for site 
│   ├─ duns (str) (O)                         // duns number for site 
│   ├─ bpns (str) (O)                         // Business Partner Number Site
│   ├─ siret (str) (O)                        // Système d'Identification du Répertoire des Établissements
├─ address (Address) (M)           
│   ├─ street (tstr) (M)
│   ├─ house_number (tstr) (M)
│   ├─ locality (tstr) (M)
│   ├─ region (tstr) (M)
│   ├─ postal_code (tstr) (M)
│   └─ country (tstr) (M)                       // ISO 3166-1 alpha-2
└─ additional_addresses [0..n]                  //(Array of Address) 
│   ├─ street (tstr) (M)
│   ├─ house_number (tstr) (M)
│   ├─ locality (tstr) (M)
│   ├─ region (tstr) (M)
│   ├─ postal_code (tstr) (M)
│   └─ country (tstr) (M)                       // ISO 3166-1 alpha-2
├── economic_operator (M) 
│   ├─ identifier  (M)                    
│   │   ├─ euid (str) (O)                       // European Unique Identifier
│   │   ├─ lei (str) (O)                        // Legal Entity Identifier per ISO 17442
│   │   ├─ tax (str) (O)                        // National tax or registration number    
│   │   ├─ gln (str) (O)                        // Global Location Number for legal entities, GS1 identifier
│   │   ├─ duns (str) (O)                       // Data Universal Numbering System, Dun & Bradstreet identifier
│   │   ├─ eori (str) (O)                       // Economic Operators Registration and Identification number, EU customs identifier
│   │   ├─ bpnl (str) (O)                       // Business Partner Number Legal entity, Catena-X identifier per ICD 0243
│   │   ├─ siren (str) (O)                      // Système d'Identification du Répertoire des ENtreprises, French company identifier
```
*Note*: M - mandatory / O - optional.

**Explanation:**

- The root object of the attestation is the `Site`.
- A `Site` is defined by its mandatory `name`, a unique `identifier` (UUID), and its primary `address`.
- It is optionally possible to add `additional_identifiers` (like GLN, DUNS, BPNS for the site) and a list of `additional_addresses`.
- Each `Site` attestation **SHALL** contain a mandatory `economic_operator` object, which links the site to the legal entity that operates it.
- The `economic_operator` object **SHALL** contain an `identifier` object with at least one official identifier of the legal entity (e.g., `euid`, `lei`, `bpnl`).

**Attestation Classification:**

This attestation type is classified as:
- **"S-EAA"** when self-issued by the economic operator operating the site.

**Top-Level Data Identifiers:**

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| parent_economic_operator_main_id | [parent](https://w3id.org/ebwv#parent).[legalIdentifier](https://w3id.org/ebwv#legalIdentifier) | Primary unique identifier of the economic operator that operates this site (preferred: EUID) | String |
| parent_economic_operator_additional_id | [parent](https://w3id.org/ebwv#parent).[identifier](https://w3id.org/ebwv#identifier) | Array of additional identifiers for the economic operator | Array of Strings |
| site_name | [schema:name](https://schema.org/name) | The name of the site | String |
| site_main_id | @id | Globally unique identifier of the site, generated by the EBW as a UUID | UUID (String) |
| site_additional_ids | [identifier](https://w3id.org/ebwv#identifier) | Array of additional site-level identifiers | Array of Strings |
| site_main_address | [hasAddress](https://w3id.org/ebwv#hasAddress) | Physical main address of the site | Object (Address) |
| site_additional_addresses | [hasAddress](https://w3id.org/ebwv#hasAddress) | Array of additional addresses associated to the site | Array of Address |

### 3.2 Mandatory attributes

**Site Attributes**

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** | **Existing Vocabularies** |
| --- | --- | --- | --- | --- |
| parent_economic_operator_main_id | [parent](https://w3id.org/ebwv#parent).[legalIdentifier](https://w3id.org/ebwv#legalIdentifier) | The Economic Operator ID containing at least one ID (preferred: EUID) | String | European Business Wallet Vocabulary v0.1 |
| site_name | [schema:name](https://schema.org/name) | The name of the site | String | The Organization Ontology |
| site_main_id | [identifier](https://w3id.org/ebwv#identifier) | A globally unique identifier created by the Economic Operator using his EBW. The identifier is an attribute of the site that will not change during the lifecycle of the site | UUID | UUID generated by the wallet via API call |
| site_main_address | [hasAddress](https://w3id.org/ebwv#hasAddress) | Physical main address of the site | Address object | Core Location Vocabulary |

**Nested Mandatory Attributes**

Applies to both `site_main_address` and entries within `site_additional_addresses`:

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| street | [thoroughfare](https://w3id.org/ebwv#thoroughfare) | Street name of the address | String |
| nr | [locatorDesignator](https://w3id.org/ebwv#locatorDesignator) | House or building number of the address | String |
| postal_code | [postCode](https://w3id.org/ebwv#postCode) | Postal code of the address | String |
| city | [postName](https://w3id.org/ebwv#postName) | City of the address | String |

### 3.3 Optional attributes

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** | **Existing Vocabularies** |
| --- | --- | --- | --- | --- |
| parent_economic_operator_additional_id | [identifier](https://w3id.org/ebwv#identifier) | Array of additional economic operator identifiers. **MAY** contain zero or more entries. **SHALL** use identifier types from Section 4.4.1 | Array of Strings [0..n] | European Business Wallet Vocabulary v0.1 |
| site_additional_ids | [identifier](https://w3id.org/ebwv#identifier) | Array of additional site identifiers associated to this site. **MAY** contain zero or more entries. **SHALL** use identifier types from Section 4.4.2 | Array of Strings [0..n] | Core Location Vocabulary |
| site_additional_addresses | [hasAddress](https://w3id.org/ebwv#hasAddress) | Array of additional addresses associated to the site (e.g., additional entrances or addresses of external/rented buildings used by the site). **MAY** contain zero or more entries | Array of Address [0..n] | Core Location Vocabulary |

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| `additional_identifiers` | [identifier](https://w3id.org/ebwv#identifier) | An object containing additional standardized identifiers for the site itself (e.g., BPNS, SIRET). | Object |
| `additional_addresses` | [hasAddress](https://w3id.org/ebwv#hasAddress) | An array of additional addresses associated with the site (e.g., other entrances, rented buildings). | [Address](https://w3id.org/ebwv#Address) |

**Economic Operator Identifier Optional Attributes**
At least one of the following sub-fields **SHALL** be provided within the `economic_operator.identifier` object.

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| `euid` | , | European Unique Identifier per Directive (EU) 2017/1132. | [Euid](https://w3id.org/ebwv#Euid) |
| `lei` | , | Legal Entity Identifier (LEI) per ISO 17442. | [Lei](https://w3id.org/ebwv#Lei) |
| `tax` | , | National tax or company registration number. | [Tin](https://w3id.org/ebwv#Tin) |
| `gln` | , | Global Location Number for legal entities (GS1 identifier). | [GlobalLocationNumber](https://w3id.org/ebwv#GlobalLocationNumber) |
| `duns` | , | Data Universal Numbering System (Dun & Bradstreet identifier). | [DunsNumber](https://w3id.org/ebwv#DunsNumber) |
| `eori` | , | Economic Operators Registration and Identification number (EU customs). | [Eori](https://w3id.org/ebwv#Eori) |
| `bpnl` | , | Business Partner Number Legal entity (Catena-X identifier). | String |
| `siren` | , | Système d'Identification du Répertoire des ENtreprises (French identifier). | String |

### 3.4 Conditional attributes

No conditional attributes are defined for this attestation type.

## 4 Metadata

Metadata describes the attestation rather than its subject.

### 4.1 Mandatory metadata

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| issuance_date | [cred:validFrom](https://www.w3.org/2018/credentials/#validFrom) | The date and time when the Site Attestation was issued (ISO 8601) | DateTime |
| expiry_date | [cred:validUntil](https://www.w3.org/2018/credentials/#validUntil) | The date and time when the Site Attestation expires (ISO 8601) | DateTime |
| issuing_entity | [cred:issuer](https://www.w3.org/2018/credentials/#issuer) | The identifier of the economic operator that issued the attestation (typically the subject entity itself for self-issued EAA) | String |
| attestation_legal_category | [attestationLegalCategory](https://w3id.org/ebwv#attestationLegalCategory) | Indicates the legal category of this attestation ("EAA") | String |
| vct |  | A unique identifier (URL or URN) for the credential type, indicating which claims must be present and which can be selectively disclosed | String |

*Note: Standard JWT claims (`iss`, `iat`, `exp`) are also mandatory.*

| **Data Identifier** | **Semantic Reference** | **Definition** | **Data type** |
| --- | --- | --- | --- |
| trust_anchor_url | [cred:termsOfUse](https://www.w3.org/2018/credentials/#termsOfUse) | URL where the trust anchor for verifying this attestation can be retrieved | URI |
| schema_version | @context | Version of the schema used for this attestation | String |

| **Data Identifier** | **Definition** | **Data type** |
| --- | --- | --- |
| `trust_anchor_url` | URL where the trust anchor for verifying this attestation can be retrieved. | URI |
| `schema_version` | Version of the schema used for this attestation. | String |

**Legal category.** This Rulebook retains the `attestation_legal_category` attribute.
Section 4.1 of the generic template replaces it with the `category` attribute of
[ETSI TS 119 472-1], whose value for this category is `eaa:eu:non-qualified`.
EW-DM-12-029, legacy ARB_25, of ARF version 3.0.0 is a SHALL that still requires
`attestation_legal_category`, so the template and the ARF disagree. The attribute is
left as written and the deviation is recorded for the rulebook quality assurance group.

### 4.2 Optional metadata


### 4.3 Conditional metadata

No conditional metadata elements are defined for this attestation type.

### 4.4 Code lists

#### 4.4.1 Economic Operator Identifier Type Codes
The `economic_operator.identifier` object **SHOULD** use one or more of the following standardized identifier types as keys:

| **Code** | **Definition** |
| --- | --- |
| `euid` | European Unique Identifier per Directive (EU) 2017/1132. |
| `lei` | Legal Entity Identifier per ISO 17442. |
| `tax` | National tax or company registration number. |
| `gln` | Global Location Number for legal entities (GS1 identifier). |
| `duns` | Data Universal Numbering System (Dun & Bradstreet identifier). |
| `eori` | Economic Operators Registration and Identification number (EU customs). |
| `bpnl` | Business Partner Number Legal entity (Catena-X identifier per ICD 0243). |
| `siren` | Système d'Identification du Répertoire des ENtreprises (French identifier). |

#### 4.4.2 Site Identifier Type Codes
The `additional_identifiers` object **SHOULD** use one or more of the following standardized site-level identifier types as keys:

| **Code** | **Definition** |
| --- | --- |
| `gln` | Global Location Number for physical locations (GS1 site-level identifier). |
| `duns` | DUNS site-level identifier issued by Dun & Bradstreet. |
| `bpns` | Business Partner Number Site (Catena-X site-level identifier per ICD 0243). |
| `siret` | Système d'Identification du Répertoire des ETablissements (French site-level identifier). |

### 4.5 Integrity rules

- The root `Site` object SHALL be present.
- `name`, `identifier`, `address`, and `economic_operator` SHALL be present and non-empty.
- The `identifier` for the site SHALL be a valid UUID.
- The `economic_operator.identifier` object SHALL contain at least one valid, non-empty identifier sub-field.
- All `Address` objects SHALL contain non-empty `street`, `house_number`, `locality`, `postal_code`, and `country`.

## 5 Formats

| Format | Supported | Identifier | Specification | Notes |
| --- | --- | --- | --- | --- |
| ISO/IEC 18013-5 mdoc | no |  | [ISO/IEC 18013-5] | Out of scope, see section 5.2 |
| SD-JWT VC | yes | see section 5.1 | [SD-JWT VC], [HAIP] |  |
| W3C VCDM | no |  | [W3C VCDM v2.0] | Not defined in this version, see section 5.3 |

### 5.1 SD-JWT VC-based encoding

The Site Attestation uses the SD-JWT VC format to allow for selective disclosure.

**Verifiable Credential Type (`vct`):** `eu.we-build:site:1`

#### 5.1.1 Attribute Encoding Table

| **Data Identifier** | **Attribute Identifier** | **Encoding Format** | **Reference/Notes** | **Disclosable** |
| --- | --- | --- | --- | --- |
| **Site Details** |  |  |  |  |
| name | `name` | String | The common name of the site. | MUST |
| identifier | `identifier` | String (UUID) | Unique identifier for the site. | MUST |
| **Additional Site Identifiers** | `additional_identifiers` | Object | Object containing other site IDs. | MUST |
| gln | `additional_identifiers.gln` | String | GS1 Global Location Number for the site. | MUST |
| duns | `additional_identifiers.duns` | String | Dun & Bradstreet number for the site. | MUST |
| bpns | `additional_identifiers.bpns` | String | Catena-X Business Partner Number for the site. | MUST |
| siret | `additional_identifiers.siret` | String | French SIRET number for the establishment. | MUST |
| **Main Address** | `address` | Object | The primary address of the site. | MUST |
| street | `address.street` | String | Street name of the primary address. | MUST |
| house\_number | `address.house_number` | String | House number of the primary address. | MUST |
| locality | `address.locality` | String | Locality of the primary address. | MUST |
| region | `address.region` | String | Region of the primary address. | MUST |
| postal\_code | `address.postal_code` | String | Postal code of the primary address. | MUST |
| country | `address.country` | String | Country of the primary address. | MUST |
| **Additional Addresses** | `additional_addresses` | Array | Array of additional site addresses. | MUST |
| **Economic Operator** | `economic_operator` | Object | The operating legal entity. | MUST |
| euid | `economic_operator.identifier.euid` | String | European Unique Identifier. | MUST |
| lei | `economic_operator.identifier.lei` | String | Legal Entity Identifier. | MUST |
| tax | `economic_operator.identifier.tax` | String | National tax/registration number. | MUST |
| bpnl | `economic_operator.identifier.bpnl` | String | Catena-X BPNL identifier. | MUST |
| **Metadata** |  |  |  |  |
| issuance_date | `iat` | Number | Issuance timestamp. | MUST NOT |
| expiry_date | `exp` | Number | Expiration timestamp. | MUST NOT |
| issuing_entity | `iss` | String | Identifier of the issuer. | MUST NOT |
| attestation\_legal\_category | `attestation_legal_category` | String | "EAA" | MUST NOT |
| vct | `vct` | String | Verifiable Credential Type. | MUST NOT |
| cnf | `cnf` | Object | Cryptographic Key Binding. | MUST NOT |
| trust_anchor_url | `trust_anchor_url` | String (URI) | Optional URL to the trust anchor. | MAY |
| schema_version | `schema_version` | String | Optional version of the schema. | MAY |

#### 5.1.2 Status Claim
For SD-JWT VC-compliant Attestations, the attestation MUST include a `status` claim if the technical validity period is greater than 24 hours.

The `status` claim SHALL be a JSON object with the following members:

| **Field** | **Type** | **Value / Constraint** |
| --- | --- | --- |
| `type` | String | SHALL be `"status-list"` |
| `status_list_credential` | String (URI) | URI of the Status List Credential document |
| `status_list_index` | Integer (>= 0) | Zero-based index into the status list |
| `status_purpose` | String | SHALL be `"revocation"` |

**Example:**
```json
{
  "status": {
    "type": "status-list",
    "status_list_credential": "https://issuer.example.com/status/site/2026",
    "status_list_index": 789,
    "status_purpose": "revocation"
  }
}
```
#### 5.1.3 Example Payload

The following is a non-normative example of a Site Attestation SD-JWT VC payload:

```
{
  "vct": "eu.we-build:site:1",
  "iss": "did:example:robert-bosch-gmbh",
  "iat": 1746000000,
  "exp": 1777536000,
  "attestation_legal_category": "EAA",
  "name": "Bosch Karlsruhe Manufacturing Site",
  "identifier": "urn:uuid:550e8400-e29b-41d4-a716-446655440000",
  "additional_identifiers": {
    "bpns": "BPNS0000000001XY",
    "gln": "4012345000016"
  },
  "address": {
    "street": "Auf der Breit",
    "house_number": "4",
    "locality": "Karlsruhe",
    "region": "Baden-Württemberg",
    "postal_code": "76227",
    "country": "DE"
  },
  "additional_addresses": [
    {
      "street": "Robert-Bosch-Strasse",
      "house_number": "2",
      "locality": "Karlsruhe",
      "region": "Baden-Württemberg",
      "postal_code": "76131",
      "country": "DE"
    }
  ],
  "economic_operator": {
    "identifier": {
      "euid": "DE.HRB.12345",
      "bpnl": "BPNL00000003CML1"
    }
  },
  "status": {
    "type": "status-list",
    "status_list_credential": "https://issuer.example.com/status/site/2026",
    "status_list_index": 789,
    "status_purpose": "revocation"
  },
  "cnf": {
    "jwk": {
      "kty": "EC",
      "crv": "P-256",
      "x": "TCAER19Zvu3OHF4j4W4vfSVoHIP1ILilDls7vCeGemc",
      "y": "ZxjiWWbZMQGHVWKVQ4hbSIirsVfuecCE6t4jT9F2HZQ"
    }
  }
}
```
Sample payloads are provided under  ../data-schemas/sd-jwt/sample-data/site-attestation-sd-jwt-sample.json

### 5.2 ISO/IEC 18013-5-compliant encoding

ISO/IEC 18013-5 is out of scope for this Rulebook.

### 5.3 W3C Verifiable Credentials Data Model-based encoding

@TODO, To be discussed: which stakeholders will support this format and which use cases require it.

## 6 Protocols

### 6.1 Issuance

This attestation is issued using OpenID for Verifiable Credential Issuance
[OpenID4VCI], as profiled by [HAIP].

### 6.2 Presentation

This attestation is presented using OpenID for Verifiable Presentations [OpenID4VP].
Only remote presentation is in scope, consistent with chapter 5, which records the
mdoc encoding as out of scope.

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

When issuing a Site Attestation, the Issuer SHALL comply with the following obligations.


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

## 9.1. Relying Party Role ( RP Instance - EUDI Wallet)

[AUTHOR] Add obligations specific to this attestation type below. Do not edit the
list above.

## 9.2. EBW Relying Party Role ( EBW Wallet - EBW Wallet)

Following the principle of mutual identification the verification in the **European Business Wallet (EBW)** ecosystem is designed as a mutual cryptographic process. Unlike traditional consumer wallet flows, EBW transactions must satisfy high-assurance, machine-to-machine (M2M) environments. Verification of EAAs is executed under two distinct conditions:

1.  **Relying Party Role:** When an EBW Owner receives a presented attestation from a Holder and must verify its cryptographic claims before providing a service or executing a transaction.
2.  **Holder Role:** When an EBW Holder receives an incoming Presentation Request and must verify the identity and system integrity of the requesting Relying Party before releasing confidential, non-public attestation data.

The system performs these verification steps to achieve three core business and regulatory objectives:
**Trust Augmentation:** Establishing the absolute cryptographic authenticity of exchanged data and validating the identity of the participating legal entities.
**Liability Allocation:** Fulfilling statutory due diligence to minimize operational risk and programmatically shift liability to the responsible party (Issuer or Holder).
**Data Protection:** Safeguarding highly confidential corporate data (e.g., ultimate beneficial ownership, control structures) stored in the EBW against unauthorized harvest or access.

## 9.2.1 Relying Party obligation during request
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

## 9.2.2. Holder and Relying Party obligation during verification

To protect the Holder and Relying Party from processing fraudulent, tampered, or stolen attestations, they  **MUST** programmatically execute the following five verification steps on all received attestations. Holder and Relying Party performing the verification steps are called Verifier within the rest of this chapter. The Verifier can perform the steps only if the EBW supports the verification steps, therefore the EBW Wallet Provider **MUST** support the following verification steps with their EBW:

### 9.2.2.1 Impact of Cryptographic Verification on Holder Liability
The mandatory validation of incoming requests protects the Holder when operating in high-security, backend-to-backend environments:

*   **Establishes Non-Repudiation (Defense Against Dispute):** By validating the signature of the Request Object against the public key attested inside the Relying Party's EBWOID, the Relying Party cannot later deny having initiated the transaction or requested the data. This protects the Holder from legal claims that they disclosed confidential business secrets without a valid, authorized request.
*   **Protects Against Impersonation (Defense Against Data Breaches):** It cryptographically proves the request did not originate from a malicious actor who simply spoofed the Relying Party's public `client_id` or metadata. Because the transaction requires a signature generated by the private key securely held within the Relying Party's hardware wallet, the Holder is guaranteed they are communicating with the actual legal entity identified in the EBWOID.
*   **Fulfills Statutory Due Diligence (Safe Harbor under GDPR):** Under data protection regulations, a corporate Holder has a legal duty to protect its confidential operational data. Executing these mandatory checks before releasing any data payload safe-harbors the Holder from charges of negligence or unauthorized data disclosure.
 ---

### 9.2.2.2 Impact of Cryptographic Verification on Relying Party Liability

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
