# LMS Quiz Audit Report

> Complete audit of every quiz generated and uploaded to the Canvas LMS during this session.
> Question content is reproduced **exactly** from the generated quiz JSON artifacts — not summarized or shortened.
> Metadata (course names, quiz IDs, publish state) is taken from the deploy report files written during this session.

**Conventions**
- **Module:** Quizzes are attached to modules at the bottom position where specified.
- **Quiz Status:** All quizzes were **Uploaded** (created in Canvas and verified — questions in order, correct answers set). Each question was uploaded with its quiz, so every question is marked **Uploaded**.
- **Publish state** is noted per quiz (Published / Unpublished–for–review).
- Each table includes an **Explanation** column to satisfy full-content capture.

---

## Course: HL7 & FHIR Basics

### Course ID: 130

#### Module: What's inside — Module ID: 812

##### Quiz: Quiz 1

- **Course Name:** HL7 & FHIR Basics | **Course ID:** 130
- **Module Name:** What's inside | **Module ID:** 812
- **Quiz Name:** Quiz 1 | **Quiz ID:** 293
- **Quiz Status:** Uploaded — Published
- **Total Questions Generated:** 14
- **Topic / Description:** Medium-difficulty assessment on HL7 FHIR basics — the need for data exchange standards, interoperability levels, the evolution from HL7 V2/V3 to FHIR, FHIR resources and anatomy, data types, encodings, releases, and the REST API model.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | What does the acronym FHIR stand for? | Federal Health Information Registry | Fast Healthcare Interoperability Resources | Flexible Health Interchange Records | Formatted Hospital Information Repository | B | FHIR stands for Fast Healthcare Interoperability Resources — a modern, web-based standard for exchanging healthcare data. |
| 2 | In the FHIR acronym, what does the word "Fast" primarily refer to? | The speed of data transmission across the network | How quickly developers can adopt the standard and become proficient | The raw processing speed of the FHIR server | The speed at which patients receive care | B | "Fast" refers to being fast to adopt and learn — not necessarily quick data exchange. Integrating with HL7 V2/V3 can take weeks, while FHIR is comparatively faster to pick up. |
| 3 | How do HL7 V2 and HL7 V3 differ in message format? | V2 is XML-based, while V3 is pipe-delimited | V2 uses a pipe-delimited message format, while V3 is XML-based and more complex | Both use JSON exclusively | V2 is a RESTful web API, while V3 is message-based | B | HL7 V2 is a message-based, pipe ( \| ) delimited format that is widely adopted; HL7 V3 is XML-based, more complex and structured, and has lower adoption. |
| 4 | In what year was HL7 FHIR launched, built on web standards? | 1989 | 2003 | 2014 | The 1960s | C | HL7 FHIR was launched in 2014 using web standards; HL7 V2 came in 1989, V3 in 2003, and CDA in 2005. |
| 5 | The UPI payments analogy is used to illustrate which idea about healthcare standards? | That healthcare data should remain on paper | That a common data exchange standard lets independent systems from different vendors interoperate | That banks should operate hospitals | That JSON is always better than XML | B | Just as UPI lets different apps and banks transact through one common standard, HL7 and FHIR let any EHR, lab, or pharmacy system exchange patient data regardless of vendor. |
| 6 | Which level of interoperability ensures a shared understanding of the meaning of the data being exchanged? | Foundational | Structural | Semantic | Technical | C | Semantic interoperability provides shared understanding of the meaning of exchanged data; foundational is basic exchange and structural ensures a consistent format. |
| 7 | Which statement best describes a FHIR "resource"? | A single data field such as gender | An addressable unit (with a URL) of a defined type that contains structured data and a version that changes when its contents change | An entire electronic health record | A low-level network protocol | B | A FHIR resource has a known identity (URL), is one of the defined resource types, contains structured data, and has a version that changes when its contents change. |
| 8 | Why is "Blood Pressure" NOT modeled as its own FHIR resource? | It is too big to model | It is too specific — it is represented within a more general resource such as Observation | It is not relevant to healthcare | It cannot be represented in JSON | B | Blood Pressure is considered "too specific" to be its own resource (gender is "too small," an EHR "too big"); it is captured via the general Observation resource. |
| 9 | In the anatomy of a FHIR resource, which part holds the human-readable summary, usually in HTML? | Metadata | Extensions | Narrative | Body | C | The Narrative is the human-readable summary (usually HTML). Metadata holds version/status, Extensions add custom fields, and the Body holds the core structured data. |
| 10 | What is the purpose of Extensions in a FHIR resource? | To delete data from the resource | To add extra, custom data without breaking FHIR compliance | To encrypt the resource contents | To store the resource's version history | B | Extensions let implementers add custom fields without breaking FHIR compliance, supporting the standard's easy-to-extend design. |
| 11 | What does the FHIR Manifesto's "80/20 rule" mean? | 80% of patients use 20% of the resources | The specification covers what about 80% of systems need, while the remaining 20% is easy to extend for custom use cases | FHIR is 80% XML and 20% JSON | 80% of projects are required to use R4 | B | The 80/20 rule means the spec covers what roughly 80% of systems need out of the box, and the remaining 20% is handled through easy extension. |
| 12 | Using FHIR's REST API, which HTTP method creates a new resource on the server? | GET | POST | PUT | DELETE | B | In the REST CRUD mapping, POST creates a new resource, GET reads, PUT updates, and DELETE removes. |
| 13 | In the FHIR URL http://hapi.fhir.org/baseR4/Patient/example, what does the "Patient" segment represent? | The base URL of the server | The resource type being requested | The unique ID of a specific instance | The encoding format | B | A FHIR URL is structured as Base URL (http://hapi.fhir.org/baseR4) / Type (Patient) / ID (example); "Patient" is the resource type. |
| 14 | Which FHIR release is described as the one most new projects use and is specified in new US regulations? | DSTU1 | DSTU2 | R4 | R3 | C | R4 (4.0.1, released 2018) is used by most new projects and is specified in new US regulations; R5 is the current published version. |

### Original Prompt Used

```text
"Course id: 123 / Quiz Name: Quiz 1 / Module ID (or Module Name): (none — push quiz only)
 / HTML Content: [HL7 FHIR Basics documentation page]"

Execution Mode (applies to all quizzes): Analyze ONLY the provided HTML; generate
10–15 medium-difficulty MCQs based only on that HTML; each = statement + 4 options
(A–D) + correct answer + short explanation; convert to LMS quiz JSON; create quiz,
upload all questions, attach to module if specified, verify; questions must be
self-contained (no module/page/section references).
```

---

## Course: FHIR Fundamentals

### Course ID: 117

#### Module: Real-World Stories — Module ID: 746

##### Quiz: Quiz 2

- **Course Name:** FHIR Fundamentals | **Course ID:** 117
- **Module Name:** Real-World Stories | **Module ID:** 746
- **Quiz Name:** Quiz 2 | **Quiz ID:** 294
- **Quiz Status:** Uploaded — Published
- **Total Questions Generated:** 14
- **Topic / Description:** Medium-difficulty assessment on FHIR data types and terminology — primitive/complex/special types, identifiers, CodeableConcepts, code systems, value sets, references, cardinality, profiles, and core resources.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | FHIR data types fall into three broad categories. Which set is correct? | Public, Private, Protected | Primitive, Complex, and Special | Clinical, Financial, Administrative | Required, Optional, Forbidden | B | FHIR data types are Primitive (atomic values like string, integer, boolean, date), Complex (structured types like HumanName and Address), and Special (domain-specific types like Quantity, Range, and Reference). |
| 2 | Which complex data type structures a person's name into prefix, given names, family name, and suffix? | Address | HumanName | ContactPoint | Identifier | B | HumanName breaks a person's name into structured components: prefix, given names, family name, and suffix. |
| 3 | Which special data type represents a measured value together with a unit, such as 185 mg/dL or 500 mg? | Range | Reference | Quantity | Period | C | Quantity represents a measured amount with a value and unit — used for vital signs, lab results, and medication dosages. |
| 4 | A normal reference expressed with a low of 90 mmHg and a high of 120 mmHg is best modeled with which data type? | Quantity | Range | Reference | Identifier | B | Range represents an interval defined by low and high boundaries — used for reference ranges, therapeutic ranges, and age ranges. |
| 5 | Which components make up a FHIR Identifier? | A username and password | System (issuing namespace/authority), value, use, and type | Only a single numeric database ID | Latitude and longitude | B | An Identifier combines a system (the issuing namespace/authority), a value (the actual ID string), a use, and a type. |
| 6 | Why might a single patient have multiple identifiers, such as an MRN, SSN, and insurance member ID? | FHIR requires exactly five identifiers per patient | Different systems or authorities each issue their own identifier for the same person | Identifiers expire and must be replaced daily | Only one identifier can ever be valid at a time | B | A patient can carry identifiers issued by different authorities/systems — MRN, SSN, driver's license, insurance member ID, passport — each from its own namespace. |
| 7 | What is the main advantage of a CodeableConcept that contains multiple codings (e.g., SNOMED CT and ICD-10) for the same concept? | It reduces the size of the resource | The same concept works across systems — e.g., SNOMED CT for clinical detail and ICD-10 for billing | It hides the diagnosis from other systems | It prevents the use of any plain-text description | B | Multiple codings let one concept (e.g., diabetes) be expressed in several terminologies at once, supporting interoperability and different needs such as billing versus clinical documentation. |
| 8 | What is the key difference between a Code System and a Value Set? | They are exactly the same thing | A Code System defines all possible codes in a terminology, while a Value Set selects which codes are allowed in a specific context | A Value Set defines all codes, while a Code System selects a subset | A Code System is only for billing and a Value Set only for labs | B | A Code System is the full dictionary of codes and meanings; a Value Set curates which codes (from one or more code systems) are valid for a particular use case. |
| 9 | Which code system is the standard for laboratory tests and clinical observations? | RxNorm | LOINC | ICD-10 | CPT | B | LOINC is the standard for laboratory tests and clinical observations; RxNorm covers medications, ICD-10 covers diagnoses, and CPT covers procedures. |
| 10 | Which code system provides standardized names for medications and drug products? | SNOMED CT | LOINC | RxNorm | CVX | C | RxNorm provides standardized names for medications and drug products; CVX is for vaccines and LOINC is for lab observations. |
| 11 | A reference written as "Patient/123" that points to a resource on the same server is which kind of reference? | Absolute reference | Relative reference | Logical reference | Contained reference | B | "Patient/123" is a relative reference (same server). An absolute reference is a full URL; a logical reference points by identifier when the ID is unknown. |
| 12 | In FHIR, what does an element with cardinality 1..1 mean? | Optional, at most one | Required, exactly one | Optional, multiple allowed | At least one, multiple allowed | B | 1..1 means required and exactly one. By contrast, 0..1 is optional/at most one, 0..* is optional/many, and 1..* is at least one/many. |
| 13 | What does a FHIR Profile do? | Creates a brand-new resource type | Constrains an existing base resource (e.g., tightening cardinality or binding values) to meet specific requirements | Encrypts the contents of a resource | Automatically deletes unused resources | B | A Profile (defined using StructureDefinition) constrains an existing resource — for example making birthDate mandatory — without creating a new resource type. |
| 14 | Which statement about the Patient resource is correct? | It directly stores clinical data such as lab results and diagnoses | It holds demographic/administrative data, while clinical data lives in other resources (e.g., Observation, Condition) that reference the Patient | It can represent only humans and never animals | It is never referenced by any other resource | B | The Patient resource captures demographic and administrative "who" information; clinical data is stored in resources such as Observation and Condition that reference the Patient. |

### Original Prompt Used

```text
"Course id: 123 / Quiz Name: Quiz 2 / Module ID (or Module Name): (none — push quiz only)
 / HTML Content: [FHIR Data Types & Terminology documentation page]"
```

---

## Course: FHIR R4 Learning Platform

### Course ID: 121

#### Module: What's inside — Module ID: 781

##### Quiz: Quiz 3

- **Course Name:** FHIR R4 Learning Platform | **Course ID:** 121
- **Module Name:** What's inside | **Module ID:** 781
- **Quiz Name:** Quiz 3 | **Quiz ID:** 295
- **Quiz Status:** Uploaded — Published
- **Total Questions Generated:** 14
- **Topic / Description:** Medium-difficulty assessment on FHIR R4 clinical resources and how they connect — Appointment, Encounter, ServiceRequest, Observation, Condition, AllergyIntolerance, Medication, Procedure, DiagnosticReport, Immunization, status lifecycles, and references.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | Which Appointment status indicates that the visit actually took place and was completed? | proposed | booked | fulfilled | noshow | C | An Appointment moves proposed → booked → fulfilled; "fulfilled" means the appointment occurred, whereas "noshow" means the patient did not attend. |
| 2 | What role does the Encounter resource play relative to other clinical resources during a visit? | It stores the patient's permanent allergy list | It acts as the organizing container/context that most clinical resources reference for a visit | It replaces the Patient resource | It is used only for billing | B | The Encounter represents the interaction and serves as the organizing container; nearly all clinical resources reference an Encounter to establish context. |
| 3 | In an Encounter, a class code of "AMB" indicates which care setting? | Emergency | Inpatient | Ambulatory (outpatient) | Virtual | C | Encounter.class uses AMB = ambulatory (outpatient), EMER = emergency, and IMP = inpatient. |
| 4 | In FHIR R4, the ServiceRequest resource replaced which older resources? | Patient and Practitioner | DiagnosticOrder and ProcedureRequest | Observation and DiagnosticReport | Encounter and Appointment | B | ServiceRequest — a request for a procedure, diagnostic, or other service — replaced the older DiagnosticOrder and ProcedureRequest resources in FHIR R4. |
| 5 | A lab Observation links back to the order that triggered it using which reference field? | subject | encounter | basedOn | performer | C | Observation.basedOn references the ServiceRequest that initiated it; subject references the Patient and encounter references the visit. |
| 6 | In a Condition resource, what is the difference between clinicalStatus and verificationStatus? | They are identical | clinicalStatus tracks the condition's state (active, resolved, etc.), while verificationStatus tracks diagnostic certainty (provisional, confirmed, etc.) | clinicalStatus is the billing code; verificationStatus is the patient's name | clinicalStatus is the onset date; verificationStatus is the provider | B | clinicalStatus = active/recurrence/inactive/remission/resolved; verificationStatus = unconfirmed/provisional/differential/confirmed/refuted (the certainty of the diagnosis). |
| 7 | In the AllergyIntolerance resource, how do "allergy" and "intolerance" differ? | An allergy is an immune-mediated reaction, while an intolerance is a non-immune adverse reaction | They mean exactly the same thing | Allergy applies only to food and intolerance only to drugs | An intolerance is always more severe than an allergy | A | An allergy is an immune-mediated reaction (e.g., hives, anaphylaxis); an intolerance is a non-immune adverse reaction (e.g., GI upset). |
| 8 | What does the "criticality" element of an AllergyIntolerance describe? | The patient's age | The potential clinical severity of a future reaction (low, high, or unable-to-assess) | The cost of treatment | The pharmacy that dispensed the drug | B | criticality estimates the potential seriousness of a future reaction to the substance — low, high, or unable-to-assess. |
| 9 | What is the difference between the Medication and MedicationRequest resources? | Medication is the prescription order; MedicationRequest is the drug product | Medication describes the drug product itself, while MedicationRequest is the prescription/order for it | They are identical | MedicationRequest can only be used in a hospital | B | Medication describes what the drug is (name, form, ingredients); MedicationRequest is the order/prescription for that medication. |
| 10 | Which sequence reflects the FHIR medication lifecycle? | Dispense → Request → Statement → Administer | Request → Dispense → Administer → Statement | Administer → Request → Dispense → Statement | Statement → Administer → Dispense → Request | B | The medication lifecycle flows MedicationRequest → MedicationDispense → MedicationAdministration → MedicationStatement. |
| 11 | A Procedure resource links to the diagnosis that justified it using which field? | vaccineCode | reasonReference (pointing to a Condition) | result | lotNumber | B | Procedure.reasonReference references the Condition that explains why the procedure was performed. |
| 12 | How does a DiagnosticReport relate to individual Observations? | It replaces them | It acts as a container that references the related Observations through its "result" field | It deletes them once the report is signed | It has no relationship to Observations | B | A DiagnosticReport presents findings and interpretation and references the individual Observations via its result field. |
| 13 | Which code system is used for the vaccineCode in an Immunization resource? | LOINC | CVX | ICD-10 | RxNorm | B | Immunization.vaccineCode uses CVX codes, the standard code set for administered vaccines. |
| 14 | Across the clinical resources, the "subject" (or "patient") reference always points to which resource, making it the central hub of the record? | Encounter | Practitioner | Patient | Organization | C | The subject/patient reference points to the Patient resource — the central hub that all clinical resources reference. |

### Original Prompt Used

```text
"Course id: 123 / Quiz Name: Quiz 3 / Module ID (or Module Name): (none — push quiz only)
 / HTML Content: [FHIR R4 clinical journey documentation page]"
```

---

## Course: FHIR Search

### Course ID: 119

#### Module: What's inside — Module ID: 802

##### Quiz: Quiz 4

- **Course Name:** FHIR Search | **Course ID:** 119
- **Module Name:** What's inside | **Module ID:** 802
- **Quiz Name:** Quiz 4 | **Quiz ID:** 296
- **Quiz Status:** Uploaded — Published
- **Total Questions Generated:** 14
- **Topic / Description:** Medium-difficulty assessment on FHIR Search and Bundles — search responses, parameter types, modifiers, prefixes, escaping, pagination, sorting, chaining, including linked resources, the _filter parameter, and error handling.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | When a search operation is executed, the results are returned as a Bundle. What Bundle.type value identifies it as a search response? | collection | transaction | searchset | batch-response | C | Search responses are always returned as a Bundle whose type is "searchset", which lets processing logic classify the bundle as a search result. |
| 2 | To match patients who speak French OR Dutch in a single parameter, how are the two values combined? | Repeating the parameter twice | Comma-separated values (e.g., language=FR,NL) | Separated by a pipe character | Joined with the word 'or' | B | Comma-separated values in one parameter express OR logic, so language=FR,NL matches patients who speak French OR Dutch. |
| 3 | How do you express AND logic so that results must satisfy two separate values of the same parameter? | Comma-separate the values | Repeat the parameter (e.g., language=FR&language=NL) | Prefix the value with 'and' | Wrap the values in parentheses | B | Repeating the parameter (language=FR&language=NL) applies AND logic, matching only results that satisfy both values. |
| 4 | Which search parameter type is used to search on coded values or identifiers, such as a LOINC code? | string | reference | token | uri | C | The token type searches on coded values or identifiers (e.g., code=http://loinc.org\|1234-5), where both a system and a code/value can be supplied. |
| 5 | For ordered parameters such as dates and numbers, what does the prefix "ge" mean? | Greater than | Greater or equal | Generally equal | Group entry | B | Prefixes for ordered parameters include eq (equal), gt (greater than), lt (less than), ge (greater or equal), and le (less or equal); "ge" means greater or equal. |
| 6 | Which string modifier requests an exact, case-sensitive match on the value? | :contains | :missing | :exact | :text | C | The :exact modifier performs an exact, case-sensitive string match, whereas :contains does a partial match and :missing tests for absent elements. |
| 7 | If a search value contains a literal delimiter character such as $, comma, or \|, how must that character be written? | It must be doubled | It must be prefixed with a backslash (\\) | It must be wrapped in quotes | It must be removed entirely | B | Because $, comma, and \| act as delimiters, a literal occurrence in a value must be escaped by prefixing it with a backslash (\\). |
| 8 | What does the _count parameter control in a search request? | The total number of matching resources allowed | The number of results returned per page (page size) | How many times the query may be retried | The number of included resource types | B | _count sets the page size (number of items returned per page); it does not limit the total number of matches. The default is typically 20, with a maximum of 1,000. |
| 9 | Cursor-based pagination has specific requirements. Which combination is correct? | Sorted on _id descending, with any page size | Sorted on _lastUpdated ascending, with a minimum _count of 20 | No sorting required, with a maximum _count of 10 | Sorted on name ascending, with a minimum _offset of 100 | B | Cursor-based pagination currently supports only searches sorted on _lastUpdated in ascending order and requires a minimum _count value of 20; the cursor token is opaque. |
| 10 | What does requesting _total=accurate ask the server to return? | No total at all | An approximate count based on database statistics | An exact count of matching resources, which may be slower | Only the first page of results | C | _total=accurate requests an exact count of matching resources, which can be slower for large datasets; estimate gives a faster approximate count and none returns no total. |
| 11 | Forward chaining lets you filter a resource by a property of a resource it references. Which operator is used? | The colon (:) | The pipe (\|) | The dot (.) | The underscore (_) | C | Forward chaining uses the dot (.) operator to follow a reference from the searched resource to a related resource, e.g., subject:Patient.name=Smith. |
| 12 | Which parameter performs reverse chaining — selecting resources based on other resources that reference them? | _include | _has | _sort | _revinclude | B | The _has parameter performs reverse chaining, finding resources that are referenced by other resources matching the given criteria (e.g., Patient?_has:Observation:subject:code=1234). |
| 13 | What is the difference between _include and _revinclude? | _include returns fewer fields, _revinclude returns more | _include pulls in resources the matches refer to, while _revinclude pulls in resources that refer to the matches | They are identical aliases | _include is for GraphQL only, _revinclude is for REST only | B | _include follows references forward to add resources the matches refer to; _revinclude follows references backward to add resources that refer to the matches. |
| 14 | By default _include follows only one level of references. What does the :iterate modifier do? | It limits results to a single resource | It disables inclusion entirely | It tells the server to recursively follow references across multiple levels | It sorts the included resources | C | The :iterate modifier tells the server to recursively follow references, including resources referenced by already-included resources (subject to server recursion limits). |

### Original Prompt Used

```text
"Quiz Name: Quiz 4 / Module ID (or Module Name): (left blank — push quiz only)
 / HTML Content: [FHIR REST APIs & Bundles / FHIR Search documentation page]"
```

---

## Course: SMART on FHIR

### Course ID: 124

#### Module: Development — Module ID: 806

##### Quiz: Quiz 5

- **Course Name:** SMART on FHIR | **Course ID:** 124
- **Module Name:** Development | **Module ID:** 806
- **Quiz Name:** Quiz 5 | **Quiz ID:** 297
- **Quiz Status:** Uploaded — Published
- **Total Questions Generated:** 14
- **Topic / Description:** Medium-difficulty assessment on SMART on FHIR — the security layer over FHIR, OAuth 2.0 and OpenID Connect, JWTs, discovery, client types, launch patterns (standalone, embed, backend), scopes, and FHIR batch vs transaction.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | What does the acronym SMART stand for in the SMART on FHIR specification? | Secure Medical Access for Real-time Treatment | Substitutable Medical Applications, Reusable Technologies | Standardized Messaging And Resource Transfer | Structured Medical API Resource Toolkit | B | SMART stands for Substitutable Medical Applications, Reusable Technologies — a profile that adds a security and identity layer on top of FHIR. |
| 2 | Base FHIR standardizes clinical data schemas, REST endpoints, and search parameters, but deliberately leaves out which capabilities that SMART supplies? | JSON formatting and resource versioning | Authentication, authorization, and active context (which patient/visit) | HTTP methods and status codes | Database storage and indexing | B | FHIR explicitly does not define security; it expects a layer on top. SMART adds authentication (identity), authorization (permissions), and launch context. |
| 3 | Beyond FHIR itself, which two established internet standards does SMART assemble to provide its security model? | SAML and LDAP | TLS and Kerberos | OAuth 2.0 and OpenID Connect (OIDC) | SOAP and WS-Security | C | SMART combines OAuth 2.0 (the authorization layer) and OpenID Connect (the identity layer) with FHIR (the clinical data layer). |
| 4 | In the OAuth 2.0 model used by SMART, which actor is the EHR's FHIR API that hosts the protected clinical data? | Resource Owner | Client | Authorization Server | Resource Server | D | The Resource Server hosts the protected resources (clinical data) and responds to requests bearing valid access tokens. The Authorization Server issues those tokens. |
| 5 | What is the primary difference between an Access Token and an ID Token? | They are interchangeable and serve the same purpose | The Access Token authorizes API requests (often an opaque string); the ID Token proves the user's identity and is always a JWT | The ID Token authorizes API requests; the Access Token proves identity | Both are always opaque strings with no internal structure | B | The Access Token (OAuth 2.0) is sent in the Bearer header to fetch data and is often opaque. The ID Token (OIDC) proves who logged in and is always a JSON Web Token. |
| 6 | A JSON Web Token (JWT) is made of three base64url-encoded parts separated by periods. What are those three parts? | Issuer, Audience, Subject | Key, Value, Checksum | Header, Payload, Signature | Scope, Claim, Token | C | A JWT consists of a Header (how to verify it), a Payload (the claims), and a Signature (proof it hasn't been altered). |
| 7 | Which SMART-specific claim in the ID token contains an absolute FHIR URL pointing to the logged-in user's own resource (e.g., a Practitioner or Patient)? | sub | aud | fhirUser | jti | C | The fhirUser claim is SMART-specific and holds the absolute FHIR URL of the logged-in user's resource, which the app can fetch to get their demographics. |
| 8 | Rather than hardcoding OAuth endpoints, a SMART app discovers them dynamically by fetching a JSON file at which standard location relative to the FHIR base URL? | /oauth/config.json | /.well-known/smart-configuration | /metadata/endpoints | /fhir/discovery | B | SMART requires the EHR to host its configuration at [FHIR_BASE]/.well-known/smart-configuration, where the app learns the authorization_endpoint, token_endpoint, jwks_uri, and supported capabilities. |
| 9 | Which client type runs on the end-user's device (browser SPA or mobile app), cannot safely hold a secret, and must therefore use PKCE? | Confidential client | Public client | Backend service client | System client | B | A public client cannot protect a secret because its code is inspectable on the user's device, so it must secure the flow with PKCE instead of a client secret. |
| 10 | In a PKCE-protected flow, how is the code_challenge derived from the code_verifier? | It is the code_verifier reversed | It is the Base64url-encoded SHA-256 hash of the code_verifier | It is a random value unrelated to the verifier | It is the verifier encrypted with the client secret | B | The challenge is BASE64URL(SHA256(verifier)). Only the challenge travels to the authorization endpoint; the verifier is sent later at token exchange and re-hashed to confirm the match. |
| 11 | In an Embed (EHR) Launch, the EHR opens the app with iss and launch query parameters. What is the launch parameter? | The user's password, encrypted | A permanent API key the app stores long-term | A short-lived, opaque context token the app echoes back but cannot decode | The FHIR base URL of the server | C | The launch parameter is a short-lived opaque token encoding the active session context. The app echoes it back in the authorization request but must never decode, store long-term, or reuse it. |
| 12 | In a Backend (system-to-system) launch with no human present, how does the server authenticate to the EHR token endpoint? | By redirecting a user to a consent screen | With grant_type=client_credentials and a JWT signed by its private key as a client assertion | By sending a username and password in the request body | By using PKCE with a code_verifier | B | Backend launch uses grant_type=client_credentials with a signed JWT client assertion (jwt-bearer). There is no browser, consent screen, or authorization code — and the token carries system/ scopes with no patient context. |
| 13 | In SMART v2 scope syntax, the action letters are c, r, u, d, s. What does the scope patient/Observation.rs grant? | Create and delete Observations only | Read and search the patient's Observations, with no write access | Full read/write/delete on all resource types | Search only, with no read access | B | In v2, r = read and s = search, so .rs grants read and search but no create, update, or delete. The patient/ context scopes it to a single patient's data. |
| 14 | What is the key difference between a FHIR batch bundle and a transaction bundle? | A batch is atomic all-or-nothing; a transaction runs entries independently | In a batch, each entry executes independently and one failure does not block the others; a transaction is atomic and rolls back entirely if any entry fails | They are identical aliases for the same operation | A batch can only read, while a transaction can only write | B | Batch entries are independent — a failure in one does not affect the rest. A transaction is all-or-nothing: if any entry fails, the whole bundle is rolled back, which is used for atomic multi-resource writes. |

### Original Prompt Used

```text
"Quiz Name: Quiz 5 / Module ID (or Module Name): (left blank — push quiz only)
 / HTML Content: [SMART on FHIR Deep Dive documentation page]"
```

---

## Course: HIPAA Master Course

### Course ID: 127

#### Module: None (course-level) — Module ID: Not Available

##### Quiz: Quiz 1

- **Course Name:** HIPAA Master Course | **Course ID:** 127
- **Module Name:** None (course-level) | **Module ID:** Not Available
- **Quiz Name:** Quiz 1 | **Quiz ID:** 284
- **Quiz Status:** Uploaded — Unpublished (left for review)
- **Total Questions Generated:** 14
- **Topic / Description:** Medium-difficulty assessment on HIPAA compliance — PHI, covered entities and business associates, the core HIPAA rules and safeguards, the Minimum Necessary rule, breach notification, penalty tiers, HITECH, and the ONC Cures Act.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | What does HIPAA stand for, and in what year was it enacted? | Health Information Privacy and Accountability Act, 1996 | Health Insurance Portability and Accountability Act, 1996 | Healthcare Information Protection and Audit Act, 2003 | Health Insurance Privacy and Access Act, 2009 | B | HIPAA is the Health Insurance Portability and Accountability Act of 1996, a set of federal standards for the lawful use and disclosure of PHI. |
| 2 | Which agency enforces HIPAA compliance? | The Centers for Disease Control (CDC) | The Office for Civil Rights (OCR), within the Department of Health and Human Services | The Federal Trade Commission (FTC) | The Office of the National Coordinator for Health IT (ONC) | B | HIPAA is regulated by the Department of Health and Human Services (HHS) and enforced by the Office for Civil Rights (OCR). |
| 3 | After data has been properly de-identified so it can no longer identify an individual, how does HIPAA treat it? | It is still PHI and remains fully subject to the Privacy Rule | It is no longer considered PHI, and the Privacy Rule no longer applies to it | It must be destroyed within 60 days | It automatically becomes the property of the OCR | B | Properly de-identified data cannot be used to identify an individual, so it is no longer PHI and the Privacy Rule no longer applies. |
| 4 | Which of the following best represents Protected Health Information (PHI)? | Only a patient's laboratory results | A patient's demographic information, medical histories, insurance information, and Social Security number | Only information that is stored electronically | Aggregated statistics that cannot identify anyone | B | PHI includes demographic data, medical/test/lab results, mental health conditions, insurance information, SSN, and other data used to identify an individual and determine care. |
| 5 | Who is required to comply with HIPAA rules? | Only hospitals | Anyone who creates, receives, maintains, or transmits electronic protected health information (ePHI) | Only government agencies | Only the patients themselves | B | Anyone who creates, receives, maintains, or transmits ePHI must comply — this covers both Covered Entities and Business Associates. |
| 6 | Which of the following is a Covered Entity under HIPAA? | A third-party billing company working for a hospital | A healthcare provider, health plan, or healthcare clearinghouse that transmits health information electronically | An IT vendor that handles PHI on behalf of a clinic | A law firm advising a health plan | B | Covered Entities are healthcare providers, health plans, and healthcare clearinghouses transmitting information electronically. Billing companies, IT vendors, and law firms handling PHI are Business Associates. |
| 7 | A software development and QA vendor that handles PHI on behalf of a hospital is classified as what, and what must it sign? | A Covered Entity; a Notice of Privacy Practices | A Business Associate; a Business Associate Agreement (BAA) | A healthcare clearinghouse; an Omnibus contract | A health plan; an enrollment form | B | An outside entity that handles PHI for a covered entity is a Business Associate and must sign a Business Associate Agreement (BAA) defining its responsibilities for protecting PHI. |
| 8 | The HIPAA Security Rule requires three categories of safeguards for ePHI. Which set is correct? | Legal, Financial, and Clinical | Administrative, Physical, and Technical | Privacy, Breach, and Omnibus | Federal, State, and Local | B | The Security Rule requires Administrative (risk analysis, training, policies), Physical (facility/device access controls), and Technical (encryption, access controls, audit logs, authentication) safeguards. |
| 9 | Which HIPAA rule specifically regulates the use and disclosure of PHI and grants patients rights over their health data? | Security Rule | Privacy Rule | Enforcement Rule | Breach Notification Rule | B | The Privacy Rule regulates the use and disclosure of PHI and grants individuals rights to access, correct, and restrict their health data. |
| 10 | The "Minimum Necessary" rule requires covered entities and business associates to do what? | Retain PHI for the minimum number of years | Limit the use, disclosure, and access of PHI to the minimum necessary to accomplish the intended purpose | Charge the minimum necessary fee for record requests | Notify the minimum number of patients after a breach | B | The Minimum Necessary rule limits use, disclosure, and access to PHI to only what is needed for the intended purpose, reducing unnecessary exposure and risk. |
| 11 | Under the Breach Notification Rule, if 500 or more people are exposed in a breach, what must the responsible organization do? | Notify only the affected individuals by email | Notify the local media within 60 days | Wait until its next annual compliance report | Notify only the OCR within 24 hours | B | If 500 or more people are exposed, the organization must notify local media within 60 days; for ten or fewer people, written or telephone notice to the affected parties is used. |
| 12 | In the OCR penalty structure, which culpability tier carries the highest maximum penalty per violation? | Tier 1 — Lack of Knowledge | Tier 2 — Reasonable Cause | Tier 3 — Willful Neglect, corrected | Tier 4 — Willful Neglect, not corrected within 30 days | D | Tier 4 (willful neglect not corrected within 30 days) carries the highest maximum penalty per violation, far above the lower-culpability tiers. |
| 13 | What is the primary purpose of the HITECH Act? | To replace HIPAA entirely | To promote the adoption and meaningful use of health IT and EHRs, and to strengthen HIPAA enforcement | To set standardized hospital pricing | To license individual physicians | B | HITECH (introduced under ARRA) promotes the adoption and meaningful use of health IT and EHRs and strengthens HIPAA enforcement and secure digital health adoption. |
| 14 | Which of the following is one of the four key provisions of the ONC Cures Act Final Rule for health IT developers? | Mandatory physician fee schedules | Information blocking prohibition | Drug pricing controls | Hospital bed quotas | B | The ONC Cures Act Final Rule's four provisions are information blocking prohibition, interoperability, API functionality, and certification — aimed at giving patients access to their electronic health information. |

### Original Prompt Used

```text
"Course id: 127 / Quiz Name: Quiz 1 / Module ID (or Module Name): (none — push quiz only)
 / HTML Content: [HIPAA Compliance Training documentation page]"
```

---

##### Quiz: Quiz 2

- **Course Name:** HIPAA Master Course | **Course ID:** 127
- **Module Name:** None (course-level) | **Module ID:** Not Available
- **Quiz Name:** Quiz 2 | **Quiz ID:** 285
- **Quiz Status:** Uploaded — Unpublished (left for review)
- **Total Questions Generated:** 14
- **Topic / Description:** Medium-difficulty assessment on practical HIPAA implementation for software teams — encryption, access control and data minimization, audit trails, Business Associate Agreements (including AI services), disaster recovery, secure development, incident response, and breach trends.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | Which encryption standards are recommended for protecting PHI at rest and in transit, respectively? | MD5 at rest; FTP in transit | AES-256 at rest; TLS 1.2+ in transit | Base64 encoding at rest; plain HTTP in transit | ROT13 at rest; Telnet in transit | B | PHI should be encrypted at rest with AES-256 and in transit with TLS 1.2+ (HTTPS); the other options are encodings or insecure protocols, not strong encryption. |
| 2 | Encrypting PHI at rest primarily protects an organization in which scenario? | When a user forgets their password | When a database backup or laptop is stolen, the data remains unreadable without the keys | When the network connection is slow | When two users edit the same record at once | B | Encryption at rest means a stolen backup or device exposes only ciphertext; without the separately stored keys the PHI remains unreadable. |
| 3 | A nurse can view only the patients in their care unit while a billing clerk sees only financial data. This is an example of what? | Data encryption | Role-based access control enforcing least privilege | A Business Associate Agreement | A disaster recovery plan | B | Role-based access control (RBAC) grants each role only the minimum access needed (least privilege), so users see only the PHI relevant to their job. |
| 4 | To confirm a patient's eligibility by age, which approach best applies data minimization? | Request the full date of birth, address, and SSN | Request only the birth year or the calculated age | Download and store the entire medical record locally | Email the full record to the whole team | B | Data minimization means using only the minimum necessary PHI; for an age check, the birth year or calculated age is sufficient rather than full DOB or SSN. |
| 5 | Which attributes must an audit log capture for every access to PHI? | Only the timestamp of access | Who accessed it, what action was taken, when, and where (the resource) | Only the patient's diagnosis | The accessing user's home address | B | Audit trails must record who, what, when, and where for each PHI access; logs should also be immutable and retained (commonly 6+ years). |
| 6 | Which characteristic is a core requirement for HIPAA audit logs? | They should be editable by any user for convenience | They must be immutable (tamper-proof), access-restricted, retained for years, and regularly reviewed | They should be deleted weekly to save space | They should be stored in plain text on the public web server | B | Audit logs must be tamper-proof, access-restricted, retained over time, and regularly reviewed to detect suspicious access patterns. |
| 7 | A team plans to store patient documents in AWS S3 and run telehealth sessions on Zoom. Before handling PHI, they must: | Do nothing, because cloud services are automatically HIPAA compliant | Sign a Business Associate Agreement (BAA) with each vendor | Only enable a login password | Proceed without any agreement | B | Any vendor that handles PHI is a business associate and requires a signed BAA; using such a vendor without a BAA is itself a HIPAA violation. |
| 8 | Which practice is HIPAA-compliant when using AI services that may process PHI? | Pasting PHI into a consumer ChatGPT or free Claude web interface | Using enterprise/API offerings that provide a signed BAA (e.g., Azure OpenAI, AWS Bedrock), or de-identifying data first | Sending PHI to any AI API without an agreement | Allowing the vendor to train its models on your PHI | B | AI services that process PHI need a BAA; use enterprise/API offerings that provide one or de-identify the data first, and never paste PHI into consumer AI tools. |
| 9 | A clinic added a third-party analytics tool to its patient portal without a BAA, and no breach occurred. Under HIPAA, this is: | Acceptable because there was no breach | Still a violation, because disclosing PHI to a vendor without a BAA breaks the rules | A problem only if a patient complains | Allowed because the tool was free | B | Sharing PHI with a vendor that has no signed BAA is a HIPAA violation in itself, even when no breach has occurred. |
| 10 | What does the "3-2-1" backup rule for protecting PHI mean? | 3 passwords, 2 administrators, 1 server | 3 copies of the data, on 2 different media, with 1 copy stored offsite | 3 backups per hour for 2 days in 1 location | 3 vendors, 2 BAAs, 1 audit | B | The 3-2-1 rule keeps 3 copies of data on 2 different media with at least 1 copy offsite; restores should also be tested regularly. |
| 11 | While testing, an engineer changes a URL from /patient/123 to /patient/124 and receives a different patient's data. This finding should be treated as: | A normal product feature | A broken-access-control (IDOR) vulnerability and a HIPAA breach risk to report and fix | A performance problem | A minor UI styling bug | B | Retrieving another patient's record by altering the ID is an Insecure Direct Object Reference (broken access control) — a serious HIPAA breach risk that must be reported and fixed. |
| 12 | Which sequence best represents the incident response process for a PHI security incident? | Notify → Ignore → Bill → Archive | Identify → Contain → Investigate → Fix → Notify → Improve | Encrypt → Train → Hire → Audit | Delete logs → Reboot → Forget | B | Incident response proceeds: Identify, Contain, Investigate, Fix, Notify (affected individuals and regulators, within 60 days), and Improve via a retrospective. |
| 13 | Which application-logging practice is HIPAA-compliant? | Writing the patient's name, SSN, and date of birth into error logs | Logging only non-identifying references such as a patient ID or a redacted/debug token | Emailing full logs containing PHI to the whole team | Storing logs in plain text accessible to everyone | B | Logs should never contain PHI in plain text; log non-identifying references (patient/user IDs) or redacted/tokenized values so the logs remain PHI-free. |
| 14 | Roughly what share of breaches involve a human element, underscoring the need for regular employee training? | About 12% | About 82% | About 50% | About 5% | B | About 82% of breaches involve a human element, which is why at least annual HIPAA training for everyone handling PHI is essential. |

### Original Prompt Used

```text
"Course id: 127 / Quiz Name: Quiz 2 / Module ID (or Module Name): (none — push quiz only)
 / HTML Content: [HIPAA Implementation Playbook documentation page]"
```

---

## Course: US Healthcare Non-technical

### Course ID: 128

#### Module: None (course-level) — Module ID: Not Available

##### Quiz: US Healthcare Market Overview

- **Course Name:** US Healthcare Non-technical | **Course ID:** 128
- **Module Name:** None (course-level) | **Module ID:** Not Available
- **Quiz Name:** US Healthcare Market Overview | **Quiz ID:** 281
- **Quiz Status:** Uploaded — Published
- **Total Questions Generated:** 14
- **Topic / Description:** Medium-difficulty assessment covering the US healthcare ecosystem, costs, payers, programs, and regulatory bodies.
- **Source note:** This quiz's questions were **provided by the user as quiz JSON** in the initial extend-implementation request (not generated from HTML). Q13 was reconstructed from corrupted JSON and Q6-D / Q8-B typo fixes were applied — both user-approved.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | Which set correctly lists the three intrinsic goals of a health system as defined by the World Health Report? | Affordability, Equity, Efficiency | Effectiveness, Responsiveness, No Financial Risk | Access, Quality, Innovation | Prevention, Diagnosis, Treatment | B | The three intrinsic goals are Effectiveness, Responsiveness, and protection from Financial Risk. |
| 2 | Employer-provided health insurance in the US originally emerged primarily as a way to do what? | Comply with a federal mandate | Reduce hospital admissions | Attract new employees | Fund Medicare and Medicaid | C | Health insurance was first used as a tool to attract new employees, with programs like Medicare and Medicaid introduced later. |
| 3 | A self-employed individual in the US is likely to face higher healthcare-related costs than a salaried employee at a large firm primarily because of which factor? | The self-employed are barred from private insurance | Group insurance offered by employers is much cheaper | The government subsidizes only the self-employed | Self-employed people use more chronic care | B | Group insurance through employers is much cheaper, so self-employed and unemployed individuals bear more healthcare costs. |
| 4 | Looking at US healthcare spending by payer, which two payer categories together account for the majority (over half) of spending? | Private Businesses and State & Local Govt | Out-of-Pocket and Other Private Revenue | Federal Govt and Out-of-Pocket | State & Local Govt and Federal Govt | C | Federal Govt (32%) plus Out-of-Pocket (27%) total 59%, the largest combined share. |
| 5 | Based on healthcare spending shares, how much larger is the Federal Government's portion compared to "Other Private Revenue"? | About 2 times | About 3 times | About 4.5 times | About 7 times | C | Federal Govt is 32% and Other Private Revenue is 7%, making the federal share roughly 4.5 times larger. |
| 6 | Which statement best reflects how US administrative costs compare with those of other countries? | The US spends 1–3% on admin vs 8% elsewhere | The US spends 8% on admin vs 1–3% in other countries | Admin costs are equal across all countries | The US spends most of every dollar on admin | B | The US spends 8% of its healthcare dollar on administrative costs, compared to 1%–3% in other countries. |
| 7 | What is identified as the single greatest cause of rising healthcare spending in the US? | High prescription drug prices | The growing prevalence of chronic disease | An aging physician workforce | Excessive hospital construction | B | The single greatest cause of rising spending is the growing prevalence of chronic disease. |
| 8 | The current US care delivery system is considered poorly matched to chronic disease because it is primarily designed for what? | Preventive and wellness care | Treating acute illnesses | Managing lifelong conditions | Behavior-change programs | B | The delivery system is designed for treating acute illnesses rather than lifelong chronic conditions. |
| 9 | Which scenario correctly distinguishes an acute medical problem from a chronic one? | Diabetes is acute; appendicitis is chronic | Strep throat is acute and self-limiting; diabetes is chronic and requires control | Both strep throat and hypertension are acute | Appendicitis is chronic and incurable | B | Strep throat and appendicitis are curable/self-limited (acute), while diabetes and hypertension are incurable and require ongoing control (chronic). |
| 10 | Which population is correctly matched to its government insurance program? | Medicare covers low-income children | Medicaid is purely federally run with no state role | Medicare covers those 65+ and under-65 individuals with disabilities or ESRD | Medicaid covers only those 65 and above | C | Medicare covers people 65+ and under-65 with disabilities/ESRD, while Medicaid is state-based for children and low-income citizens. |
| 11 | Which figures correctly show that Medicaid + CHIP cover a larger share of the population than Medicare? | Medicare 21%, Medicaid+CHIP 18% | Medicare 18%, Medicaid+CHIP 21% | Both cover 18% | Medicare 32%, Medicaid+CHIP 16% | B | About 18% of the US population is covered under Medicare and 21% under Medicaid + CHIP. |
| 12 | Funds collected through State Taxes ultimately reach healthcare providers through which path? | State Taxes → Private Insurance → Providers | State Taxes → Medicaid (State) → Public Insurance → Providers | State Taxes → Out of Pocket → Providers | State Taxes → Medicare (Federal) → Public Insurance → Providers | B | State Taxes flow into Medicaid (State), then Public Insurance, and finally to Healthcare Providers. |
| 13 | When comparing the US and Canada, which pairing is accurate? | US single-payer; Canada multi-payer | US spends ~18% of total spending with poor outcomes; Canada spends ~12% with better outcomes | Both provide universal coverage to all citizens | Canada has higher dissatisfaction than the US | B | The US spends ~18% of total spending with poor outcomes, while Canada spends ~12% with better outcomes and universal basic access. |
| 14 | Which regulatory or standards organization is correctly matched to its role? | FDA accredits hospitals affecting CMS reimbursement | The ONC for Health IT drives the nationwide shift from paper to electronic medical records | CDC owns SNOMED-CT clinical terminology | DICOM administers Medicare and Medicaid | B | The ONC for Health IT focuses on implementing health IT for the shift to electronic medical records; JCAHO accredits, IHTSDO owns SNOMED-CT, and CMS administers Medicare/Medicaid. |

### Original Prompt Used

```text
"I now want to extend the existing implementation to support quiz creation and MCQ uploads...
 Course ID: 128 ... [full quiz JSON provided by the user] ...
 DO NOT touch, modify, refactor, or optimize the existing page/content upload flow."
(Questions for this quiz were supplied by the user as JSON, then validated and uploaded.)
```

---

##### Quiz: Quiz 2

- **Course Name:** US Healthcare Non-technical | **Course ID:** 128
- **Module Name:** None (course-level) | **Module ID:** Not Available
- **Quiz Name:** Quiz 2 | **Quiz ID:** 282
- **Quiz Status:** Uploaded — Unpublished (left for review)
- **Total Questions Generated:** 14
- **Topic / Description:** Medium-difficulty assessment on US Healthcare Provider Markets — provider segments, care settings, hospital and ED operations, billing/coding, long-term & post-acute care, chronic disease management, and clinical/revenue workflows.
- **Note:** Questions were originally written referencing source structure; revised to be **self-contained** and re-synced.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | In the US healthcare provider ecosystem, which stakeholder sits at the center, with payers, providers, life sciences, and suppliers all connecting through it? | Payers | The patient | Hospitals | Regulators | B | The patient sits at the center of the ecosystem; payers, providers, life sciences, and suppliers all connect through the patient relationship. |
| 2 | Which category absorbs the largest share of US healthcare spending? | Prescription drugs (~9%) | Physician & clinical services (~21%) | Hospital care (~32%) | Administrative overhead | C | About 32% of spend goes to hospital care, versus ~21% for physician & clinical services and ~9% for prescription drugs. |
| 3 | What distinguishes a Doctor of Osteopathic Medicine (DO) from an MD? | DOs are barred from surgical specialties | DOs additionally train in osteopathic manipulative treatment | DOs do not complete a residency | DOs require fewer years of training overall | B | Both MDs and DOs can practice in every specialty; DOs additionally train in osteopathic manipulative treatment. |
| 4 | Nurse Practitioners (NPs) hold full practice authority in how many US states? | All 50 states | 27+ states | Fewer than 10 states | Only in federally designated rural states | B | NPs have full practice authority in 27+ states, and about 88% of them work in primary care. |
| 5 | A patient is placed in Observation Status. Under which Medicare part is this billed, and which rule guides the admit-versus-observation decision? | Part A; the 100-day rule | Part B; the two-midnight rule | Part A; EMTALA | Part D; the formulary rule | B | Observation pays under Medicare Part B (not Part A), and the two-midnight rule guides whether to admit or observe. |
| 6 | Outpatient / ambulatory care accounts for approximately what share of all patient encounters? | 25-30% | 40-50% | 75-80% | About 33% | C | Ambulatory care accounts for 75-80% of all encounters and keeps absorbing procedures once done inpatient. |
| 7 | Under Medicare, skilled nursing facility (SNF) coverage of up to 100 days is contingent on which precondition? | A referral from a retail clinic | A qualifying 3-day inpatient hospital stay | Prior enrollment in hospice | A private-pay deposit | B | Medicare covers up to 100 SNF days, but only after a qualifying 3-day inpatient stay. |
| 8 | In the emergency department, an ESI level 1 patient falls into which category, and which law mandates screening regardless of ability to pay? | Non-urgent; HIPAA | Resuscitation; EMTALA | Urgent; HRRP | Emergent; CLIA | B | ESI 1 = Resuscitation (e.g., cardiac arrest, severe trauma), and EMTALA mandates medical screening regardless of ability to pay. |
| 9 | Which hospital ownership type makes up the largest share of US hospitals? | For-profit (~21%) | Government, non-federal (~16%) | Non-profit community (~58%) | Federal (~3%) | C | Non-profit community hospitals are ~58% of US hospitals, the largest share; examples include Ascension, Mayo, and Cleveland Clinic. |
| 10 | A coder needs to record the patient's diagnoses on a claim. Which code set is the correct one to use? | CPT | ICD-10-CM | HCPCS Level II | DRG | B | ICD-10-CM (~70K codes) captures diagnoses; CPT covers procedures/services, HCPCS Level II covers supplies/drugs/DME, and DRG groups inpatient stays for payment. |
| 11 | What is the primary role of a Pharmacy Benefit Manager (PBM)? | It manufactures generic drugs for pharmacies | It sits between payers and pharmacies — adjudicating claims, managing formularies, and negotiating manufacturer rebates | It licenses and credentials pharmacists | It sets the normal ranges for vital signs | B | PBMs sit between payers and pharmacies, adjudicating claims, managing formularies, and negotiating manufacturer rebates — a major lever on drug spending. |
| 12 | For an adult breathing room air, which SpO₂ value is considered the normal threshold? | ≥95% | <92% | <88% | Exactly 90% | A | Normal SpO₂ is ≥95% on room air; <92% is concerning and <88% is critical (COPD differs). |
| 13 | Chronic conditions are responsible for approximately what share of US healthcare spending? | About 33% | About 50% | About 75% | About 9% | C | Chronic conditions drive ~75% of US healthcare spending and ~90% of clinic visits. |
| 14 | Poor care transitions between settings (e.g., hospital to home or SNF) are estimated to drive what share of Medicare 30-day readmissions? | About 5% | About 20% | About 50% | About 75% | B | Poor transitions drive roughly 20% of Medicare 30-day readmissions — every hand-off is treated as a safety event. |

### Original Prompt Used

```text
"Quiz Name: Quiz 2 / Module ID (or Module Name): don't add it on module only push quiz
 / HTML Content: [Healthcare Provider Markets documentation page]"
```

---

##### Quiz: Quiz 3

- **Course Name:** US Healthcare Non-technical | **Course ID:** 128
- **Module Name:** None (course-level) | **Module ID:** Not Available
- **Quiz Name:** Quiz 3 | **Quiz ID:** 283
- **Quiz Status:** Uploaded — Published (per the user instruction "publish quiz 3"; the creation report recorded the unpublished state at creation time)
- **Total Questions Generated:** 14
- **Topic / Description:** Medium-difficulty assessment on the US healthcare payer market and workflows — payer nomenclature, cost-sharing, payment models, health plan types, Medicare/Medicaid, consumer-driven accounts, and claims/EDI processing.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | In US healthcare, who or what is a "payer"? | The patient who receives the medical services | An entity other than the patient that finances or reimburses the cost of health services, such as insurance carriers or employers | The physician who delivers the care | The clearinghouse that transmits the claim | B | A payer is an entity other than the patient that finances or reimburses health service costs — typically insurance carriers, third-party payers, or health plan sponsors (employers/unions). |
| 2 | A fixed dollar amount a member pays each time they visit a physician, regardless of the total charge, is known as what? | Deductible | Coinsurance | Co-pay | Premium | C | A co-pay is a fixed dollar amount paid at the time of service regardless of the total charge; it also helps discourage unnecessary visits. |
| 3 | After a member has met their annual deductible, what does a 20% coinsurance arrangement mean? | The member pays 80% and the insurer pays 20% of covered expenses | The member pays 20% and the insurer pays 80% of covered expenses until the out-of-pocket limit is reached | The member pays nothing further for the rest of the year | The insurer pays only after a second deductible is met | B | With 20% coinsurance, once the deductible is met the insurer pays 80% and the member pays 20% of covered expenses until the out-of-pocket limit is reached. |
| 4 | Once a member reaches their annual out-of-pocket maximum, what happens to additional covered expenses for the remainder of that year? | The member continues paying 20% coinsurance | The deductible resets and must be paid again | The insurer pays 100% of additional covered expenses | The member pays 50% of further costs | C | After the out-of-pocket maximum is reached, the insurer covers 100% of additional covered expenses for the rest of the year. |
| 5 | Which is a primary drawback of the fee-for-service (FFS) payment model? | It pays providers a fixed amount per patient regardless of services | It offers little incentive for efficiency and can encourage unnecessary care and duplicate tests | It prevents providers from being paid for emergency care | It only rewards providers who meet quality targets | B | Because FFS pays per service (volume), it offers little incentive for efficient care and can encourage unnecessary services and duplicate tests, raising overall cost. |
| 6 | Under a capitation payment model, how is a provider paid? | A separate fee for each individual service performed | A fixed amount per enrolled patient per month, regardless of the number of services used | A bonus paid only when quality metrics are achieved | One payment that covers an entire treatment episode | B | Capitation pays a fixed amount per enrollee per month regardless of services used, shifting utilization risk to the provider and encouraging prevention and efficiency. |
| 7 | A single payment that covers a joint-replacement patient's pre-surgery evaluation, the surgery and hospital stay, and post-operative rehabilitation is an example of which payment model? | Fee-for-service | Capitation | Episode / bundled payment | Pay for coordination | C | Episode/bundled payments provide a single payment for a group of related services that may span multiple providers and settings, such as a joint replacement. |
| 8 | Under the CMS Hospital Value-Based Purchasing approach to pay-for-performance, how are high-performing hospitals rewarded? | CMS pays an identical flat bonus to every hospital | CMS withholds a portion of regular DRG payments and redistributes it to high-performing hospitals | Hospitals bill patients directly for quality achievements | Medicare doubles the hospital's capitation rate | B | In Hospital Value-Based Purchasing, CMS withholds a small portion of regular DRG payments and redistributes those funds to reward higher-performing hospitals. |
| 9 | Compared with a PPO, a defining feature of an HMO is that it generally: | Covers out-of-network care at the same rate as in-network care | Requires a primary care physician and referrals to see specialists | Charges higher premiums and provides no care coordination | Does not cover preventive services | B | HMOs require a primary care physician and referrals for specialists and generally cover only in-network care (except emergencies), with lower premiums and strong coordination. |
| 10 | Which statement about a Health Savings Account (HSA) is accurate? | It is funded only by the employer and forfeited at year-end | It is paired with a high-deductible health plan, can be funded by employee and/or employer, rolls over year to year, and can be invested | Contributions are after-tax and all withdrawals are taxed | It is available to anyone regardless of their health plan | B | An HSA is paired with a high-deductible health plan, allows employee and/or employer contributions, rolls over annually, can be invested, and offers tax-free withdrawals for qualified medical expenses. |
| 11 | Which population does Medicare primarily cover? | All low-income adults and children | People 65 and older, plus certain younger people with permanent disability or chronic kidney disease | Only active-duty military members and veterans | Only people enrolled in employer-sponsored plans | B | Medicare is the federal program for people 65 and older and certain younger individuals with permanent disability or chronic kidney disease. |
| 12 | Which Medicare part covers doctor visits, preventive screenings, and medical equipment and requires a monthly premium? | Part A | Part B | Part C | Part D | B | Part B (medical insurance) covers physician visits, preventive screenings, and medical equipment and requires a monthly premium; Part A covers inpatient hospital care. |
| 13 | Which statement about Medicaid is accurate? | It is funded and administered entirely by the federal government | It is jointly funded by federal and state governments, with states setting coverage within federal guidelines | It covers only people aged 65 and older | It is a privately sold insurance product | B | Medicaid is a joint state-federal program for low-income and disabled people; states set their own coverage and payment policies within federal guidelines. |
| 14 | For electronic claims using HIPAA X12 transactions, which description is correct? | 837 sends payment details to the provider; 835 sends claim data to the payer | 837 sends patient/claim and procedure data to the payer; 835 returns payment and adjudication details to the provider | Both 837 and 835 are used only for member enrollment | 837 verifies eligibility; 835 requests prior authorization | B | The X12 837 transmits patient/claim and procedure data to the payer; the X12 835 returns payment and adjudication (remittance) details to the provider. |

### Original Prompt Used

```text
"Quiz Name: Quiz 3 / Module ID (or Module Name): (none — push quiz only)
 / HTML Content: [Payer Market documentation page]"
followed by: "publish quiz 3"
```

---

## Course: HIPAA Compliance Training

### Course ID: 118

#### Module: What's inside — Module ID: 714

##### Quiz: Quiz 1 (Copied from Course 127)

- **Course Name:** HIPAA Compliance Training | **Course ID:** 118
- **Module Name:** What's inside | **Module ID:** 714
- **Quiz Name:** Quiz 1 | **Quiz ID:** 298
- **Quiz Status:** Copied & Published
- **Total Questions:** 14
- **Source:** Copied from Course 127 Quiz ID 284 (2026-06-24)
- **Topic / Description:** Medium-difficulty assessment on HIPAA compliance — PHI, covered entities and business associates, the core HIPAA rules and safeguards, the Minimum Necessary rule, breach notification, penalty tiers, HITECH, and the ONC Cures Act.

> **Note:** Questions are identical to Course 127 Quiz 1 (id 284). See that section for full question content.

---

## Course: HIPAA Implementation Playbook

### Course ID: 129

#### Module: What's inside — Module ID: 811

##### Quiz: Quiz 2 (Copied from Course 127)

- **Course Name:** HIPAA Implementation Playbook | **Course ID:** 129
- **Module Name:** What's inside | **Module ID:** 811
- **Quiz Name:** Quiz 2 | **Quiz ID:** 299
- **Quiz Status:** Copied & Published
- **Total Questions:** 14
- **Source:** Copied from Course 127 Quiz ID 285 (2026-06-24)
- **Topic / Description:** Medium-difficulty assessment on practical HIPAA implementation for software teams — encryption, access control and data minimization, audit trails, Business Associate Agreements (including AI services), disaster recovery, secure development, incident response, and breach trends.

> **Note:** Questions are identical to Course 127 Quiz 2 (id 285). See that section for full question content.

---

## Course: US Healthcare Market Overview

### Course ID: 120

#### Module: What's inside — Module ID: 768

##### Quiz: Quiz 1 (Copied from Course 128)

- **Course Name:** US Healthcare Market Overview | **Course ID:** 120
- **Module Name:** What's inside | **Module ID:** 768
- **Quiz Name:** Quiz 1 | **Quiz ID:** 300
- **Quiz Status:** Copied & Published
- **Total Questions:** 14
- **Source:** Copied from Course 128 Quiz ID 281 (2026-06-24)
- **Topic / Description:** Medium-difficulty assessment covering the US healthcare ecosystem, costs, payers, programs, and regulatory bodies.

> **Note:** Questions are identical to Course 128 "US Healthcare Market Overview" quiz (id 281). See that section for full question content.

---

## Course: Healthcare Provider Markets

### Course ID: 125

#### Module: What's inside — Module ID: 807

##### Quiz: Quiz 2 (Copied from Course 128)

- **Course Name:** Healthcare Provider Markets | **Course ID:** 125
- **Module Name:** What's inside | **Module ID:** 807
- **Quiz Name:** Quiz 2 | **Quiz ID:** 301
- **Quiz Status:** Copied & Published
- **Total Questions:** 14
- **Source:** Copied from Course 128 Quiz ID 282 (2026-06-24)
- **Topic / Description:** Medium-difficulty assessment on US Healthcare Provider Markets — provider segments, care settings, hospital and ED operations, billing/coding, long-term & post-acute care, chronic disease management, and clinical/revenue workflows.

> **Note:** Questions are identical to Course 128 Quiz 2 (id 282). See that section for full question content.

---

## Course: Healthcare Payer Market & Workflows

### Course ID: 126

#### Module: What's inside — Module ID: 809

##### Quiz: Quiz 3 (Copied from Course 128)

- **Course Name:** Healthcare Payer Market & Workflows | **Course ID:** 126
- **Module Name:** What's inside | **Module ID:** 809
- **Quiz Name:** Quiz 3 | **Quiz ID:** 302
- **Quiz Status:** Copied & Published
- **Total Questions:** 14
- **Source:** Copied from Course 128 Quiz ID 283 (2026-06-24)
- **Topic / Description:** Medium-difficulty assessment on the US healthcare payer market and workflows — payer nomenclature, cost-sharing, payment models, health plan types, Medicare/Medicaid, consumer-driven accounts, and claims/EDI processing.

> **Note:** Questions are identical to Course 128 Quiz 3 (id 283). See that section for full question content.

---

## Course: Master Course

### Course ID: 123

#### Module: None (course-level) — Module ID: Not Available

##### Quiz: Quiz Master 4

- **Course Name:** Master Course | **Course ID:** 123
- **Module Name:** None (course-level) | **Module ID:** Not Available
- **Quiz Name:** Quiz Master 4 | **Quiz ID:** 311
- **Quiz Status:** Uploaded — Unpublished
- **Total Questions Generated:** 5
- **Topic / Description:** Assessment on FHIR Search operations — search result types, URL encoding, search contexts, request processing order, and search parameters.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | What resource type does a FHIR Search operation return? | Patient | Bundle | Observation | ResourceList | B | FHIR Search operations always return results as a Bundle resource containing the matching resources. |
| 2 | Why should URLs be encoded in FHIR search requests? | To reduce server memory usage | To ensure special characters are transmitted correctly | To encrypt the request | To improve authentication | B | URL encoding ensures that special characters (like spaces, ampersands, etc.) are transmitted correctly and interpreted properly by the server. |
| 3 | Which of the following is NOT one of the three FHIR search contexts? | System-level | Type-level | Compartment | Session-level | D | The three FHIR search contexts are System-level, Type-level, and Compartment. Session-level is not a valid FHIR search context. |
| 4 | According to FHIR Search, what is applied first when processing a search request? | Sorting | Paging | Filters | Included resources | C | When processing a search request, filters are applied first to narrow down the results, then sorting, paging, and finally included resources are added. |
| 5 | Which statement best describes a FHIR Search Parameter? | It is used only for authentication. | It defines how users log in to the server. | It specifies filters or options that control search results. | It replaces FHIR resources. | C | A FHIR Search Parameter defines filters or options that control how search results are filtered, sorted, or returned. |

---

##### Quiz: Quiz Master 5

- **Course Name:** Master Course | **Course ID:** 123
- **Module Name:** None (course-level) | **Module ID:** Not Available
- **Quiz Name:** Quiz Master 5 | **Quiz ID:** 312
- **Quiz Status:** Uploaded — Unpublished
- **Total Questions Generated:** 5
- **Topic / Description:** Assessment on SMART on FHIR — introduction, standards, authentication/authorization layers, and ID token claims.

| # | Question | A | B | C | D | Correct Answer | Explanation |
| - | -------- | - | - | - | - | -------------- | ----------- |
| 1 | Why was SMART on FHIR introduced? | To replace FHIR resources | To provide a security and authorization layer for FHIR APIs | To eliminate REST APIs | To replace OAuth 2.0 | B | SMART on FHIR was introduced to provide a standardized security and authorization layer on top of FHIR APIs, enabling secure app launches and data access. |
| 2 | Which standard defines the structure of healthcare resources like Patient and Observation? | OAuth 2.0 | OpenID Connect | FHIR | JWT | C | FHIR (Fast Healthcare Interoperability Resources) defines the structure of healthcare resources like Patient, Observation, and other clinical data types. |
| 3 | Which combination correctly represents the three major standards used in SMART on FHIR? | FHIR + SOAP + XML | FHIR + OAuth 2.0 + OpenID Connect | JWT + GraphQL + OAuth | REST + XML + OAuth | B | SMART on FHIR combines three standards: FHIR for clinical data, OAuth 2.0 for authorization, and OpenID Connect for authentication/identity. |
| 4 | Which statement best describes the difference between FHIR and SMART on FHIR? | SMART replaces the FHIR data model. | SMART changes all FHIR endpoints. | SMART adds authentication, authorization, and launch context while keeping the FHIR data model unchanged. | SMART only supports mobile applications. | C | SMART on FHIR adds security layers (authentication, authorization) and launch context on top of FHIR without changing the underlying FHIR data model or endpoints. |
| 5 | Which claim in a SMART ID Token provides the URL of the logged-in user's FHIR resource? | iss | aud | sub | fhirUser | D | The fhirUser claim in a SMART ID Token contains the absolute FHIR URL pointing to the logged-in user's resource (e.g., Practitioner or Patient). |

---

# Final Summary

| Course ID | Course Name | Module | Quiz Count | Total Questions |
| --------- | ----------- | ------ | ---------- | --------------- |
| 123 | Master Course | None (course-level) | 2 | 10 |
| 130 | HL7 & FHIR Basics | What's inside (812) | 1 | 14 |
| 117 | FHIR Fundamentals | Real-World Stories (746) | 1 | 14 |
| 121 | FHIR R4 Learning Platform | What's inside (781) | 1 | 14 |
| 119 | FHIR Search | What's inside (802) | 1 | 14 |
| 124 | SMART on FHIR | Development (806) | 1 | 14 |
| 118 | HIPAA Compliance Training | What's inside (714) | 1 | 14 |
| 129 | HIPAA Implementation Playbook | What's inside (811) | 1 | 14 |
| 120 | US Healthcare Market Overview | What's inside (768) | 1 | 14 |
| 125 | Healthcare Provider Markets | What's inside (807) | 1 | 14 |
| 126 | Healthcare Payer Market & Workflows | What's inside (809) | 1 | 14 |
| 127 | HIPAA Master Course (source) | None (course-level) | 2 | 28 |
| 128 | US Healthcare Non-technical (source) | None (course-level) | 3 | 42 |
| **Total** | — | — | **17** | **220** |

**Audit notes**
- **Quiz redistribution (2026-06-24):** The 5 FHIR-related quizzes originally deployed to Course 123 were redistributed to individual courses (130, 117, 121, 119, 124) with each quiz now attached to the bottom of its course's designated module and published.
- **HIPAA quiz copy (2026-06-24):** HIPAA quizzes from Course 127 were copied to dedicated courses:
  - Quiz 1 (id 284) → Course 118 "HIPAA Compliance Training" as Quiz 1 (id 298), attached to module "What's inside" (714)
  - Quiz 2 (id 285) → Course 129 "HIPAA Implementation Playbook" as Quiz 2 (id 299), attached to module "What's inside" (811)
- **US Healthcare quiz copy (2026-06-24):** US Healthcare quizzes from Course 128 were copied to dedicated courses and attached to modules:
  - Quiz 1 (id 281) → Course 120 "US Healthcare Market Overview" as Quiz 1 (id 300), attached to module "What's inside" (768) @13
  - Quiz 2 (id 282) → Course 125 "Healthcare Provider Markets" as Quiz 2 (id 301), attached to module "What's inside" (807) @11
  - Quiz 3 (id 283) → Course 126 "Healthcare Payer Market & Workflows" as Quiz 3 (id 302), attached to module "What's inside" (809) @14
- **Module attachment:** All copied quizzes (FHIR, HIPAA, US Healthcare) are attached to modules in their respective courses. Only source quizzes in Courses 127 and 128 remain at course level.
- **Master Course quizzes (2026-06-25):** Two new quizzes deployed to Course 123:
  - Quiz Master 4 (id 311) — 5 questions on FHIR Search operations
  - Quiz Master 5 (id 312) — 5 questions on SMART on FHIR
- **All 220 questions are marked Uploaded** — each was created in Canvas as part of its quiz and verified (count, order, correct answers). Copied quizzes were verified against source.
- **Publish state:**
  - **Published:** All quizzes in courses 130, 117, 121, 119, 124, 118, 129, 120, 125, 126; Course 128 Quiz 1 (id 281) and Quiz 3 (id 283)
  - **Unpublished:** Course 123 Quiz Master 4 (id 311), Quiz Master 5 (id 312); Course 127 Quiz 1 (id 284), Quiz 2 (id 285); Course 128 Quiz 2 (id 282)
- **Quiz IDs:**
  - Course 123 → 311 (Quiz Master 4), 312 (Quiz Master 5)
  - Course 130 → 293 (Quiz 1)
  - Course 117 → 294 (Quiz 2)
  - Course 121 → 295 (Quiz 3)
  - Course 119 → 296 (Quiz 4)
  - Course 124 → 297 (Quiz 5)
  - Course 118 → 298 (Quiz 1, copied from 127)
  - Course 129 → 299 (Quiz 2, copied from 127)
  - Course 120 → 300 (Quiz 1, copied from 128)
  - Course 125 → 301 (Quiz 2, copied from 128)
  - Course 126 → 302 (Quiz 3, copied from 128)
  - Course 127 → 284 (Quiz 1), 285 (Quiz 2) — source quizzes retained
  - Course 128 → 281 (Quiz 1), 282 (Quiz 2), 283 (Quiz 3) — source quizzes retained
- **Source of content:** Question content reproduced exactly from the generated quiz JSON files under `content/<course>/quizzes/`; copied quizzes replicated via Canvas API from source quizzes; course names, quiz IDs, and publish state taken from deployment logs.
