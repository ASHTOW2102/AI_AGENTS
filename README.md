# 🤖 AI_AGENTS

A growing collection of practical, self-contained AI agents built with Python, each a standalone `audit()` check with its own tests.

## Agent catalog

| Agent | Purpose | Runs without an API key |
|---|---|---:|
| [DocBrief](DocBrief/) | Summarizes uploaded documents | No |
| [HealthPlanner](HealthPlanner/) | Creates personalized health plans | No |
| [SpeakScore](SpeakScore/) | Transcribes and scores speaking practice | No |
| [UK Housing Agent](uk-housing-agent/) | Explains UK housing costs and guidance | Partly |
| [IncidentTriage](IncidentTriage/) | Converts incident reports into secret-safe action plans | Yes |
| [PromptShield](PromptShield/) | Detects prompt injection and unsafe tool-use requests | Yes |
| [SchemaScout](SchemaScout/) | Profiles CSV data and detects schema drift | Yes |
| [MailSift](MailSift/) | Privately triages email urgency and phishing signals | Yes |
| [PlanGraph](PlanGraph/) | Finds critical paths and dependency risks in project plans | Yes |
| [EnvDoctor](EnvDoctor/) | Audits environment configuration without exposing values | Yes |
| [OpenAPISentry](OpenAPISentry/) | Audits OpenAPI quality and authentication coverage | Yes |
| [A11yScout](A11yScout/) | Audits static HTML accessibility basics | Yes |
| [ChangeScribe](ChangeScribe/) | Generates release notes from Conventional Commits | Yes |
| [LocaleLens](LocaleLens/) | Checks translation catalogs for structural drift | Yes |
| [RetryRight](RetryRight/) | Audits HTTP retry traces for resilience and idempotency risks | Yes |
| [HookSentry](HookSentry/) | Audits webhook delivery security, replay, and ordering risks | Yes |
| [ADRGuard](ADRGuard/) | Audits architecture decision records for completeness and lifecycle hygiene | Yes |
| [CoverageCompass](CoverageCompass/) | Prioritizes risky test gaps from coverage.py JSON | Yes |
| [UKBillCheck](UKBillCheck/) | Recalculates UK household energy bills and flags mismatches | Yes |
| [MeetingPulse](MeetingPulse/) | Audits meeting participation, decisions, and action ownership | Yes |
| [BackupBeacon](BackupBeacon/) | Audits backup freshness, protection, and restore-test evidence | Yes |
| [CacheGuard](CacheGuard/) | Audits HTTP response caching for privacy and correctness risks | Yes |
| [FlagDoctor](FlagDoctor/) | Audits feature-flag ownership, expiry, rollout, and cleanup hygiene | Yes |
| [CronGuard](CronGuard/) | Audits scheduled jobs for overlap, retry, and collision risks | Yes |
| [PIIGuard](PIIGuard/) | Detects and masks likely personal data before files are shared | Yes |
| [LogSentry](LogSentry/) | Audits structured application logs for operational warning signals | Yes |
| [CookieCheck](CookieCheck/) | Audits web cookie settings for common security weaknesses | Yes |
| [QueueWatch](QueueWatch/) | Audits message queues for backlog and consumer risks | Yes |
| [SLAWatch](SLAWatch/) | Audits support tickets for SLA and ownership risks | Yes |
| [ConfigDiff](ConfigDiff/) | Finds risky drift between baseline and current configuration | Yes |
| [CertWatch](CertWatch/) | Audits TLS certificate inventory before outages occur | Yes |
| [CostPulse](CostPulse/) | Audits cloud cost snapshots for budget and tagging risks | Yes |
| [HeaderHawk](HeaderHawk/) | Audits HTTP security headers and browser protections | Yes |
| [RedirectRadar](RedirectRadar/) | Finds unsafe or inefficient HTTP redirect chains | Yes |
| [FormGuard](FormGuard/) | Audits web form definitions for privacy and security risks | Yes |
| [SecretLease](SecretLease/) | Audits secret inventories for rotation and ownership risks | Yes |
| [RetentionCheck](RetentionCheck/) | Audits data-retention rules for privacy and deletion gaps | Yes |
| [QuotaSentry](QuotaSentry/) | Audits API quotas and rate-limit configurations | Yes |
| [AccessReview](AccessReview/) | Audits user access exports for stale and excessive privileges | Yes |
| [ReleaseReady](ReleaseReady/) | Audits software releases for rollout and rollback readiness | Yes |
| [DNSGuard](DNSGuard/) | Audits DNS records for mail and domain-security gaps | Yes |
| [InvoiceAudit](InvoiceAudit/) | Recalculates invoices and flags payment-data inconsistencies | Yes |
| [ConsentLedger](ConsentLedger/) | Audits consent records for evidence and expiry gaps | Yes |
| [SessionSentry](SessionSentry/) | Audits application session policies for account risks | Yes |
| [RobotsGuard](RobotsGuard/) | Audits robots.txt rules for accidental exposure and blocking | Yes |
| [VendorWatch](VendorWatch/) | Audits third-party vendors for assurance and ownership gaps | Yes |
| [ChangeWindow](ChangeWindow/) | Audits production changes for timing and coordination risks | Yes |
| [TokenScope](TokenScope/) | Audits API token metadata for excessive permissions | Yes |
| [LicenseLens](LicenseLens/) | Audits dependency licenses for policy and attribution risks | Yes |
| [DomainExpiry](DomainExpiry/) | Audits domain portfolios for renewal and ownership risks | Yes |
| [StorageGuard](StorageGuard/) | Audits object-storage buckets for exposure and protection gaps | Yes |
| [BranchShield](BranchShield/) | Audits repository branch-protection configurations | Yes |
| [MFAWatch](MFAWatch/) | Audits account inventories for multi-factor authentication gaps | Yes |
| [RunbookReady](RunbookReady/) | Audits operational runbooks for incident readiness | Yes |
| [ImageBudget](ImageBudget/) | Audits web images for performance and accessibility budgets | Yes |
| [AlertNoise](AlertNoise/) | Audits monitoring alerts for noise and ownership risks | Yes |
| [PasswordGuard](PasswordGuard/) | Audits password policies for weak authentication controls | Yes |
| [ContainerCheck](ContainerCheck/) | Audits container settings for runtime hardening gaps | Yes |
| [FirewallLens](FirewallLens/) | Audits firewall rules for exposure and governance risks | Yes |
| [SitemapScout](SitemapScout/) | Audits sitemap entries for indexing and freshness problems | Yes |
| [MaskingAudit](MaskingAudit/) | Audits sensitive-data fields for masking coverage | Yes |
| [ServiceCatalog](ServiceCatalog/) | Audits service catalogs for ownership and lifecycle gaps | Yes |
| [HealthProbe](HealthProbe/) | Audits service health-check definitions for reliability gaps | Yes |
| [ScriptSentry](ScriptSentry/) | Audits third-party web scripts for supply-chain risks | Yes |
| [PortGuard](PortGuard/) | Audits network service inventories for exposed risky ports | Yes |
| [EncryptionAudit](EncryptionAudit/) | Audits dataset encryption policies and key governance | Yes |
| [PaginationGuard](PaginationGuard/) | Audits API pagination settings for reliability risks | Yes |
| [EnvParity](EnvParity/) | Audits deployment environments for configuration parity | Yes |
| [LinkSentinel](LinkSentinel/) | Audits website links for availability and redirect problems | Yes |
| [PinDoctor](PinDoctor/) | Audits dependency pinning and package-source hygiene | Yes |
| [OwnershipMap](OwnershipMap/) | Audits operational assets for ownership coverage | Yes |
| [StatusPageAudit](StatusPageAudit/) | Audits public status-page readiness and maintenance | Yes |
| [EmailTemplateAudit](EmailTemplateAudit/) | Audits transactional email templates for compliance gaps | Yes |
| [MobilePermission](MobilePermission/) | Audits mobile-app permission requests for privacy risks | Yes |
| [DataFreshness](DataFreshness/) | Audits datasets for freshness and pipeline ownership gaps | Yes |
| [SchemaContract](SchemaContract/) | Audits data contracts for compatibility and governance gaps | Yes |
| [MigrationGuard](MigrationGuard/) | Audits database migrations for destructive changes and rollout risks | Yes |
| [IndexAdvisor](IndexAdvisor/) | Audits database index inventories for performance risks | Yes |
| [PatchWindow](PatchWindow/) | Audits vulnerability patch plans for overdue remediation | Yes |
| [ArtifactIntegrity](ArtifactIntegrity/) | Audits build artifacts for integrity and provenance gaps | Yes |
| [ReplicationWatch](ReplicationWatch/) | Audits database replicas for lag and resilience gaps | Yes |
| [OnCallCoverage](OnCallCoverage/) | Audits on-call schedules for coverage and escalation gaps | Yes |
| [ResourceTagger](ResourceTagger/) | Audits cloud resources for cost-allocation tag gaps | Yes |
| [ModelCardAudit](ModelCardAudit/) | Audits AI model cards for transparency and risk gaps | Yes |
| [PromptVersion](PromptVersion/) | Audits production prompts for versioning and evaluation gaps | Yes |
| [CORSCompass](CORSCompass/) | Audits CORS policies for unsafe cross-origin access | Yes |
| [SBOMScout](SBOMScout/) | Audits software bills of materials for supply-chain evidence gaps | Yes |
| [TerraformPlanGuard](TerraformPlanGuard/) | Reviews Terraform plans for destructive infrastructure changes | Yes |
| [DataLineageAudit](DataLineageAudit/) | Audits dataset lineage and retention metadata | Yes |
| [IncidentTimeline](IncidentTimeline/) | Validates incident chronology, actors, and evidence | Yes |
| [DependencyFreshness](DependencyFreshness/) | Prioritises stale and lagging dependencies | Yes |
| [LLMEvidenceAudit](LLMEvidenceAudit/) | Audits generated answers for evidence and uncertainty signals | Yes |
| [CIWorkflowAudit](CIWorkflowAudit/) | Audits CI jobs for privilege and reproducibility risks | Yes |
| [DatasetFairness](DatasetFairness/) | Screens group outcome rates for material disparities | Yes |
| [APIErrorCatalog](APIErrorCatalog/) | Audits API error contracts for safety and consistency | Yes |
| [DRObjectiveAudit](DRObjectiveAudit/) | Audits recovery objectives and exercise evidence | Yes |
| [DataQualityGate](DataQualityGate/) | Enforces null, duplicate, and volume quality gates | Yes |
| [PromptCostGuard](PromptCostGuard/) | Estimates LLM workflow costs and checks budgets | Yes |
| [MLDriftWatch](MLDriftWatch/) | Screens numerical feature summaries for drift | Yes |
| [RegexRiskAudit](RegexRiskAudit/) | Flags risky regular-expression structures | Yes |
| [DependencyCycleAudit](DependencyCycleAudit/) | Detects service dependency cycles and missing references | Yes |
| [SyntheticMonitorAudit](SyntheticMonitorAudit/) | Audits synthetic-monitor coverage and alerting | Yes |
| [APIDeprecationAudit](APIDeprecationAudit/) | Audits endpoint sunset and migration readiness | Yes |
| [AuditTrailAudit](AuditTrailAudit/) | Audits security-event accountability and integrity | Yes |
| [CircuitBreakerAudit](CircuitBreakerAudit/) | Audits dependency circuit-breaker readiness | Yes |
| [FileUploadPolicy](FileUploadPolicy/) | Audits file-upload security controls | Yes |
| [GraphQLQueryBudget](GraphQLQueryBudget/) | Enforces GraphQL depth and complexity budgets | Yes |
| [IdempotencyKeyAudit](IdempotencyKeyAudit/) | Audits mutation idempotency safeguards | Yes |
| [LogSamplingAudit](LogSamplingAudit/) | Audits unsafe log-sampling policies | Yes |
| [MaintenanceScheduleAudit](MaintenanceScheduleAudit/) | Audits maintenance windows and rollback readiness | Yes |
| [MessageContractAudit](MessageContractAudit/) | Audits event-message contract governance | Yes |
| [ObservabilityCoverage](ObservabilityCoverage/) | Audits service telemetry coverage | Yes |
| [RequestTimeoutAudit](RequestTimeoutAudit/) | Audits outbound request timeout policies | Yes |
| [DataResidencyAudit](DataResidencyAudit/) | Audits declared dataset hosting regions | Yes |
| [ExternalEndpointAudit](ExternalEndpointAudit/) | Audits external endpoint safeguards | Yes |
| [CacheKeyAudit](CacheKeyAudit/) | Audits cache-key isolation and variation | Yes |
| [APIResponseBudget](APIResponseBudget/) | Audits API response size and pagination budgets | Yes |
| [ClockSkewAudit](ClockSkewAudit/) | Audits distributed-system clock synchronisation | Yes |
| [CompressionPolicyAudit](CompressionPolicyAudit/) | Audits response compression safety and efficiency | Yes |
| [ConnectionPoolAudit](ConnectionPoolAudit/) | Audits database connection-pool safeguards | Yes |
| [DeploymentHealthGate](DeploymentHealthGate/) | Enforces deployment health and rollback gates | Yes |
| [ErrorBudgetAudit](ErrorBudgetAudit/) | Audits reliability error-budget consumption | Yes |
| [MemoryLimitAudit](MemoryLimitAudit/) | Audits workload memory capacity and headroom | Yes |
| [OAuthRedirectAudit](OAuthRedirectAudit/) | Audits OAuth redirects and PKCE enforcement | Yes |
| [SearchIndexAudit](SearchIndexAudit/) | Audits search-index completeness and freshness | Yes |
| [WebSocketPolicyAudit](WebSocketPolicyAudit/) | Audits WebSocket security controls | Yes |
| [DataExportAudit](DataExportAudit/) | Audits sensitive-data export safeguards | Yes |
| [CanaryAnalysis](CanaryAnalysis/) | Compares canary and baseline rollout health | Yes |
| [DatabaseLockAudit](DatabaseLockAudit/) | Audits database lock contention | Yes |
| [DependencySLAAudit](DependencySLAAudit/) | Audits dependency service-level performance | Yes |
| [EgressPolicyAudit](EgressPolicyAudit/) | Audits workload outbound network rules | Yes |
| [GarbageCollectionAudit](GarbageCollectionAudit/) | Audits runtime GC pressure and pauses | Yes |
| [HTTPMethodAudit](HTTPMethodAudit/) | Audits unsafe HTTP method exposure | Yes |
| [JWTClaimAudit](JWTClaimAudit/) | Audits JWT claim requirements | Yes |
| [KubernetesPDBAudit](KubernetesPDBAudit/) | Audits disruption budgets and replicas | Yes |
| [LoadBalancerAudit](LoadBalancerAudit/) | Audits load-balancer resilience settings | Yes |
| [MetricCardinalityAudit](MetricCardinalityAudit/) | Audits metric cardinality risks | Yes |
| [NetworkLatencyAudit](NetworkLatencyAudit/) | Audits network latency and packet loss | Yes |
| [ObjectLifecycleAudit](ObjectLifecycleAudit/) | Audits object-storage lifecycle rules | Yes |
| [QueryTimeoutAudit](QueryTimeoutAudit/) | Audits database query timeouts | Yes |
| [ReplicaCapacityAudit](ReplicaCapacityAudit/) | Audits workload replica capacity | Yes |
| [SecretsMountAudit](SecretsMountAudit/) | Audits workload secret mounts | Yes |
| [TenantIsolationAudit](TenantIsolationAudit/) | Audits multi-tenant data isolation | Yes |
| [TracePropagationAudit](TracePropagationAudit/) | Audits distributed trace propagation | Yes |
| [BatchJobAudit](BatchJobAudit/) | Audits batch-job safety and duration | Yes |
| [EndpointOwnershipAudit](EndpointOwnershipAudit/) | Audits API endpoint ownership | Yes |
| [RollbackEvidenceAudit](RollbackEvidenceAudit/) | Audits rollback test evidence | Yes |
| [SQLParameterizationAudit](SQLParameterizationAudit/) | Screens SQL templates for unsafe interpolation | Yes |
| [BrowserStorageAudit](BrowserStorageAudit/) | Audits sensitive browser-side storage | Yes |
| [TLSCipherAudit](TLSCipherAudit/) | Audits TLS protocol and cipher inventories | Yes |
| [LocaleFallbackAudit](LocaleFallbackAudit/) | Audits translation fallback coverage | Yes |
| [CSVInjectionAudit](CSVInjectionAudit/) | Detects spreadsheet formula injection in CSV data | Yes |
| [FeatureStoreParity](FeatureStoreParity/) | Compares offline and online feature definitions | Yes |
| [TrafficShiftAudit](TrafficShiftAudit/) | Audits staged traffic rollout plans | Yes |
| [KubernetesHPAAudit](KubernetesHPAAudit/) | Audits Kubernetes autoscaler configuration | Yes |
| [ClientRetryBudget](ClientRetryBudget/) | Audits bounded client retry policies | Yes |
| [ContainerImageLifecycle](ContainerImageLifecycle/) | Audits container image pinning and maintenance metadata | Yes |
| [ModelServingSLOAudit](ModelServingSLOAudit/) | Audits model-serving SLO and saturation signals | Yes |
| [LoginAbuseAudit](LoginAbuseAudit/) | Audits login abuse and recovery protections | Yes |
| [CertificateChainAudit](CertificateChainAudit/) | Audits certificate-chain trust and hostname validation | Yes |
| [DatabaseTransportAudit](DatabaseTransportAudit/) | Audits database encryption and connection restrictions | Yes |
| [ExperimentGuardrailAudit](ExperimentGuardrailAudit/) | Audits product experiment guardrails and assignment controls | Yes |
| [MobileDeepLinkAudit](MobileDeepLinkAudit/) | Audits mobile deep-link authorization and validation | Yes |
| [APIKeyRotationAudit](APIKeyRotationAudit/) | Audits API-key rotation and ownership | Yes |
| [DataDeletionEvidenceAudit](DataDeletionEvidenceAudit/) | Tracks data-deletion requests and completion evidence | Yes |
| [BuildArtifactRetentionAudit](BuildArtifactRetentionAudit/) | Audits build-artifact retention and access | Yes |
| [IncidentCommunicationAudit](IncidentCommunicationAudit/) | Audits incident stakeholder update records | Yes |
| [RedisKeyPolicyAudit](RedisKeyPolicyAudit/) | Audits Redis key naming, TTLs, and personal-data exposure | Yes |
| [KubernetesQuotaAudit](KubernetesQuotaAudit/) | Audits namespace resource quota utilization and ownership | Yes |
| [APIContentNegotiationAudit](APIContentNegotiationAudit/) | Audits API request and response media-type contracts | Yes |
| [DatabaseVacuumAudit](DatabaseVacuumAudit/) | Flags database vacuum debt and transaction ID age | Yes |
| [EventConsumerLagAudit](EventConsumerLagAudit/) | Audits event-consumer lag, capacity, and alert coverage | Yes |
| [ConsentRevocationAudit](ConsentRevocationAudit/) | Tracks downstream confirmation of consent revocations | Yes |
| [MobilePinningAudit](MobilePinningAudit/) | Audits mobile certificate-pinning and release bypass settings | Yes |
| [AnalyticsEventPrivacyAudit](AnalyticsEventPrivacyAudit/) | Checks analytics events for privacy and retention risks | Yes |
| [BackupEncryptionAudit](BackupEncryptionAudit/) | Audits backup encryption and encryption-key management | Yes |
| [CloudFailoverReadinessAudit](CloudFailoverReadinessAudit/) | Checks regional failover objectives and exercise freshness | Yes |
| [RateLimitRuntimeAudit](RateLimitRuntimeAudit/) | Reviews runtime rate-limit health and tenant isolation | Yes |
| [QueueDeadLetterAudit](QueueDeadLetterAudit/) | Audits dead-letter retention, backlog, and redrive controls | Yes |
| [FeatureFlagLifecycleAudit](FeatureFlagLifecycleAudit/) | Finds expired flags and missing production rollback plans | Yes |
| [WebhookReliabilityAudit](WebhookReliabilityAudit/) | Reviews webhook retries, signatures, and duplicate handling | Yes |
| [ServiceAccountLeastPrivilegeAudit](ServiceAccountLeastPrivilegeAudit/) | Flags excessive and stale service-account permissions | Yes |
| [ObjectStorePublicAccessAudit](ObjectStorePublicAccessAudit/) | Checks object-store exposure, logging, and encryption | Yes |
| [SessionCookiePolicyAudit](SessionCookiePolicyAudit/) | Audits session-cookie security attributes and lifetime | Yes |
| [ThirdPartyStatusAudit](ThirdPartyStatusAudit/) | Reviews vendor status, escalation, SLA, and continuity records | Yes |
| [PIIRedactionCoverageAudit](PIIRedactionCoverageAudit/) | Checks sensitive-field redaction coverage and evidence | Yes |
| [DatabaseMigrationSafetyAudit](DatabaseMigrationSafetyAudit/) | Reviews database migration recovery and lock-safety plans | Yes |
| [CostAnomalyEvidenceAudit](CostAnomalyEvidenceAudit/) | Audits cloud-cost anomaly alerting and investigation records | Yes |
| [BackupRestoreDrillAudit](BackupRestoreDrillAudit/) | Checks restore drill coverage, RTO, integrity, and evidence | Yes |
| [DNSSECConfigAudit](DNSSECConfigAudit/) | Reviews DNSSEC signing and safe key rollover metadata | Yes |
| [GraphQLAuthzAudit](GraphQLAuthzAudit/) | Checks GraphQL sensitive-field authorization coverage | Yes |
| [BatchIdempotencyAudit](BatchIdempotencyAudit/) | Audits retryable batch jobs for duplicate-write safeguards | Yes |
| [KubernetesNetworkPolicyAudit](KubernetesNetworkPolicyAudit/) | Reviews namespace default-deny network isolation | Yes |
| [DataArchiveRetrievalAudit](DataArchiveRetrievalAudit/) | Checks archive retrieval procedures, timing, and ownership | Yes |
| [EncryptionKeyUsageAudit](EncryptionKeyUsageAudit/) | Audits cryptographic key purpose, use, and export controls | Yes |
| [LogIntegrityAudit](LogIntegrityAudit/) | Reviews centralized log tamper protection and retention | Yes |
| [MobileBackupPrivacyAudit](MobileBackupPrivacyAudit/) | Checks sensitive app data and tokens in mobile backups | Yes |
| [SLOAlertThresholdAudit](SLOAlertThresholdAudit/) | Compares alert thresholds with service-level objectives | Yes |
| [DeploymentApprovalAudit](DeploymentApprovalAudit/) | Audits production deployment approval and review evidence | Yes |
| [SearchRelevanceDriftAudit](SearchRelevanceDriftAudit/) | Checks search evaluation quality and segment coverage | Yes |
| [LocalizationCoverageAudit](LocalizationCoverageAudit/) | Reviews locale string coverage and fallback risk | Yes |
| [OAuthScopeDriftAudit](OAuthScopeDriftAudit/) | Audits OAuth scope grants and consent safeguards | Yes |
| [PackageProvenanceAudit](PackageProvenanceAudit/) | Checks dependency source, version pinning, and integrity evidence | Yes |
| [ClockNTPReadinessAudit](ClockNTPReadinessAudit/) | Reviews time-source redundancy, drift, and sync freshness | Yes |
| [DatabaseReplicaLagAudit](DatabaseReplicaLagAudit/) | Checks replica lag, health, and promotion-test evidence | Yes |
| [KafkaPartitionBalanceAudit](KafkaPartitionBalanceAudit/) | Audits partition balance and under-replication metrics | Yes |
| [DataContractCompatibilityAudit](DataContractCompatibilityAudit/) | Compares producer fields with consumer contract requirements | Yes |
| [AccessibilityContrastAudit](AccessibilityContrastAudit/) | Checks measured contrast ratios and unlabeled controls | Yes |
| [TLSCertificateRenewalAudit](TLSCertificateRenewalAudit/) | Reviews certificate expiry and renewal readiness | Yes |
| [APIRequestSizeAudit](APIRequestSizeAudit/) | Audits API body, streaming, and decompression size bounds | Yes |
| [PrivacyRetentionEnforcementAudit](PrivacyRetentionEnforcementAudit/) | Checks retention limits, deletion jobs, and evidence | Yes |
| [BackupImmutabilityAudit](BackupImmutabilityAudit/) | Reviews backup immutability and administrator separation | Yes |
| [KubernetesPodSecurityAudit](KubernetesPodSecurityAudit/) | Checks pod privilege, host access, and filesystem controls | Yes |
| [CISecretExposureAudit](CISecretExposureAudit/) | Flags CI workflows that could expose credentials | Yes |
| [EmailDeliverabilityAudit](EmailDeliverabilityAudit/) | Reviews email authentication and bounce-rate metadata | Yes |
| [FrontendCSPAudit](FrontendCSPAudit/) | Audits browser Content Security Policy configuration | Yes |
| [APISchemaEvolutionAudit](APISchemaEvolutionAudit/) | Checks API schema diffs for breaking evolution changes | Yes |
| [CacheStampedeAudit](CacheStampedeAudit/) | Reviews cache miss coordination and stale fallback controls | Yes |
| [KubernetesIngressTLSAudit](KubernetesIngressTLSAudit/) | Audits ingress TLS coverage and HTTPS enforcement | Yes |
| [ModelPromptInjectionEvalAudit](ModelPromptInjectionEvalAudit/) | Reviews prompt-injection evaluation coverage and outcomes | Yes |
| [MLFeatureFreshnessAudit](MLFeatureFreshnessAudit/) | Checks model feature freshness and quality thresholds | Yes |
| [DataPipelineBackfillAudit](DataPipelineBackfillAudit/) | Reviews backfill chunking, checkpointing, and validation | Yes |
| [ObjectLockRetentionAudit](ObjectLockRetentionAudit/) | Checks object-lock retention and bypass permissions | Yes |
| [MobileCertificateTransparencyAudit](MobileCertificateTransparencyAudit/) | Reviews mobile certificate-transparency enforcement | Yes |
| [SSHKeyRotationAudit](SSHKeyRotationAudit/) | Checks SSH key age, ownership, and revocation hygiene | Yes |
| [ServerlessColdStartAudit](ServerlessColdStartAudit/) | Reviews function cold-start latency and mitigation coverage | Yes |
| [SupplyChainAttestationAudit](SupplyChainAttestationAudit/) | Checks artifact attestation and trusted builder evidence | Yes |
| [NotificationPreferenceAudit](NotificationPreferenceAudit/) | Audits notification consent and unsubscribe enforcement | Yes |
| [RobotsIndexabilityAudit](RobotsIndexabilityAudit/) | Checks production crawler directives and sitemap readiness | Yes |
| [InternationalPhoneValidationAudit](InternationalPhoneValidationAudit/) | Reviews phone validation, normalization, and recovery policies | Yes |
| [ContainerRuntimeSeccompAudit](ContainerRuntimeSeccompAudit/) | Checks container seccomp and privilege restrictions | Yes |
| [ProductionReadinessEvidenceAudit](ProductionReadinessEvidenceAudit/) | Checks release runbook, rollback, and recovery evidence | Yes |
| [ApiPaginationContractAudit](ApiPaginationContractAudit/) | Checks bounded API pagination and cursor consistency | Yes |
| [BrowserCacheControlAudit](BrowserCacheControlAudit/) | Reviews browser and shared-cache rules for sensitive resources | Yes |
| [KubernetesImagePullAudit](KubernetesImagePullAudit/) | Checks image version pinning and private-registry pull settings | Yes |
| [LLMOutputSchemaAudit](LLMOutputSchemaAudit/) | Reviews model output validation and recovery safeguards | Yes |
| [MFARecoveryAudit](MFARecoveryAudit/) | Checks MFA reset, backup-code, and recovery protections | Yes |
| [RPORecoveryPointAudit](RPORecoveryPointAudit/) | Compares backup and replication evidence with RPO targets | Yes |
| [DNSChangeSafetyAudit](DNSChangeSafetyAudit/) | Reviews DNS change rollback and propagation preparation | Yes |
| [FeatureFlagTargetingAudit](FeatureFlagTargetingAudit/) | Checks rollout limits, cohort stability, and kill switches | Yes |
| [PaymentWebhookReconciliationAudit](PaymentWebhookReconciliationAudit/) | Reviews payment webhook verification and ledger reconciliation | Yes |
| [SQLTransactionSafetyAudit](SQLTransactionSafetyAudit/) | Checks transaction rollback, isolation, and lock budgets | Yes |
| [CustomerExportSafetyAudit](CustomerExportSafetyAudit/) | Reviews authorization and delivery safeguards for data exports | Yes |
| [MobileBiometricFallbackAudit](MobileBiometricFallbackAudit/) | Checks biometric failure fallback and local-data safeguards | Yes |
| [SecretExpiryCoverageAudit](SecretExpiryCoverageAudit/) | Reviews secret expiry, rotation alerts, and ownership | Yes |
| [QueueVisibilityTimeoutAudit](QueueVisibilityTimeoutAudit/) | Compares queue timeouts with processing and concurrency metrics | Yes |
| [SearchIndexLagAudit](SearchIndexLagAudit/) | Checks search indexing freshness and failed-document metrics | Yes |
| [TraceSamplingCoverageAudit](TraceSamplingCoverageAudit/) | Reviews trace sampling coverage and sensitive attributes | Yes |
| [CloudIAMDriftAudit](CloudIAMDriftAudit/) | Compares cloud IAM permissions with role baselines | Yes |
| [StorageReplicationAudit](StorageReplicationAudit/) | Checks object replication status, lag, and policy coverage | Yes |
| [DataQualityDistributionAudit](DataQualityDistributionAudit/) | Reviews aggregate data drift and completeness statistics | Yes |
| [DependencyLicenseCompatibilityAudit](DependencyLicenseCompatibilityAudit/) | Compares dependency licenses with allowed policy | Yes |
| [APIIdempotencyContractAudit](APIIdempotencyContractAudit/) | Checks write endpoints for idempotency-key contracts | Yes |
| [OAuthSessionLifecycleAudit](OAuthSessionLifecycleAudit/) | Reviews token rotation, revocation, and lifetime settings | Yes |
| [RateLimitFairnessAudit](RateLimitFairnessAudit/) | Checks tenant fairness and noisy-neighbor protections | Yes |
| [OpenTelemetryAttributeCardinalityAudit](OpenTelemetryAttributeCardinalityAudit/) | Reviews metric dimensions for cardinality growth risks | Yes |
| [KubernetesReadinessProbeAudit](KubernetesReadinessProbeAudit/) | Checks workload probe configuration against startup timing | Yes |
| [KubernetesResourceRequestAudit](KubernetesResourceRequestAudit/) | Audits container CPU and memory request/limit coverage | Yes |
| [DBConnectionTLSAudit](DBConnectionTLSAudit/) | Reviews database client TLS and certificate verification | Yes |
| [DataLineageCompletenessAudit](DataLineageCompletenessAudit/) | Checks dataset lineage source and consumer coverage | Yes |
| [MLModelRollbackAudit](MLModelRollbackAudit/) | Reviews model artifact and schema rollback readiness | Yes |
| [LLMEvalDatasetGovernanceAudit](LLMEvalDatasetGovernanceAudit/) | Checks evaluation dataset provenance and leakage controls | Yes |
| [FileUploadMalwareScanAudit](FileUploadMalwareScanAudit/) | Reviews upload scanning and quarantine safeguards | Yes |
| [WebhookReplayProtectionAudit](WebhookReplayProtectionAudit/) | Checks webhook timestamp and replay-window protections | Yes |
| [PasswordResetAbuseAudit](PasswordResetAbuseAudit/) | Reviews password-reset throttling and token controls | Yes |
| [TenantQuotaIsolationAudit](TenantQuotaIsolationAudit/) | Checks tenant quota enforcement and identity binding | Yes |
| [CloudKMSKeyPolicyAudit](CloudKMSKeyPolicyAudit/) | Reviews managed-key rotation and permission separation | Yes |
| [ObjectStoreLifecycleCoverageAudit](ObjectStoreLifecycleCoverageAudit/) | Checks object lifecycle cleanup and archive coverage | Yes |
| [BackupScheduleCoverageAudit](BackupScheduleCoverageAudit/) | Audits backup schedule, interval, retention, and success | Yes |
| [DisasterRecoveryExerciseAudit](DisasterRecoveryExerciseAudit/) | Checks recovery exercise freshness and scenario coverage | Yes |
| [MobileClipboardPrivacyAudit](MobileClipboardPrivacyAudit/) | Reviews sensitive mobile clipboard exposure safeguards | Yes |
| [WebSocketAuthRefreshAudit](WebSocketAuthRefreshAudit/) | Checks authentication renewal on long-lived connections | Yes |
| [FrontendSourceMapExposureAudit](FrontendSourceMapExposureAudit/) | Reviews production source-map publishing controls | Yes |
| [APIErrorDisclosureAudit](APIErrorDisclosureAudit/) | Checks API errors for stack traces and sensitive details | Yes |
| [CronJobOverlapAudit](CronJobOverlapAudit/) | Reviews scheduler overlap and missed-run controls | Yes |
| [EmailUnsubscribePropagationAudit](EmailUnsubscribePropagationAudit/) | Checks unsubscribe propagation across sender systems | Yes |
| [BuildReproducibilityAudit](BuildReproducibilityAudit/) | Reviews build environment and artifact reproducibility evidence | Yes |
| [APICacheValidatorAudit](APICacheValidatorAudit/) | Reviews API validators and safe cache revalidation policy | Yes |
| [GraphQLComplexityBudgetAudit](GraphQLComplexityBudgetAudit/) | Checks query depth, complexity, and batching limits | Yes |
| [OAuthPKCEConfigAudit](OAuthPKCEConfigAudit/) | Reviews public-client PKCE and redirect validation settings | Yes |
| [WebAuthnChallengeAudit](WebAuthnChallengeAudit/) | Checks challenge freshness and authenticator origin validation | Yes |
| [KubernetesRolloutStrategyAudit](KubernetesRolloutStrategyAudit/) | Reviews rollout availability and rollback configuration | Yes |
| [DatabaseIndexUsageAudit](DatabaseIndexUsageAudit/) | Checks index redundancy and unindexed critical query paths | Yes |
| [QueueRetryBackoffAudit](QueueRetryBackoffAudit/) | Reviews retry bounds, backoff, jitter, and terminal handling | Yes |
| [ServiceHealthDependencyAudit](ServiceHealthDependencyAudit/) | Checks health probes for downstream dependency coupling | Yes |
| [CloudEgressDNSAudit](CloudEgressDNSAudit/) | Reviews outbound network scope, DNS controls, and logging | Yes |
| [DataAnonymizationRiskAudit](DataAnonymizationRiskAudit/) | Checks de-identification and re-identification risk evidence | Yes |
| [MLModelFairnessMonitorAudit](MLModelFairnessMonitorAudit/) | Reviews group performance monitoring and disparity thresholds | Yes |
| [PaymentRefundReconciliationAudit](PaymentRefundReconciliationAudit/) | Checks refund provider status and ledger reconciliation | Yes |
| [ObjectVersioningAudit](ObjectVersioningAudit/) | Reviews object versioning and deletion recovery safeguards | Yes |
| [DNSFailoverHealthAudit](DNSFailoverHealthAudit/) | Checks DNS failover health checks and failback readiness | Yes |
| [SaaSOffboardingAudit](SaaSOffboardingAudit/) | Reviews vendor account closure and data-return evidence | Yes |
| [HSTSHeaderAudit](HSTSHeaderAudit/) | Checks HTTP Strict Transport Security policy coverage | Yes |
| [APISunsetNoticeAudit](APISunsetNoticeAudit/) | Reviews API deprecation and sunset communication records | Yes |
| [DataDeletionPipelineAudit](DataDeletionPipelineAudit/) | Checks deletion workers, retry paths, and completion evidence | Yes |
| [APIResponseCompressionAudit](APIResponseCompressionAudit/) | Reviews response compression scope and secret-reflection risk | Yes |
| [ContainerReadOnlyFilesystemAudit](ContainerReadOnlyFilesystemAudit/) | Checks container root filesystem and writable mount restrictions | Yes |
| [PIIDataFlowMappingAudit](PIIDataFlowMappingAudit/) | Reviews personal-data purpose, destinations, and controls | Yes |
| [APISecurityHeadersAudit](APISecurityHeadersAudit/) | Checks required HTTP security headers and referrer policy | Yes |
| [BrowserPermissionsPolicyAudit](BrowserPermissionsPolicyAudit/) | Reviews browser capability grants and iframe scoping | Yes |
| [KubernetesAutoscalingStabilityAudit](KubernetesAutoscalingStabilityAudit/) | Checks autoscaler bounds, metrics, and backend capacity | Yes |
| [DatabaseBackupConsistencyAudit](DatabaseBackupConsistencyAudit/) | Reviews snapshot consistency, integrity, and restore evidence | Yes |
| [DataPartitionSkewAudit](DataPartitionSkewAudit/) | Checks aggregate partition size and workload skew | Yes |
| [MLModelCalibrationAudit](MLModelCalibrationAudit/) | Reviews model calibration metrics and threshold evidence | Yes |
| [LLMToolPermissionAudit](LLMToolPermissionAudit/) | Checks agent tool scope, approval, and audit logging | Yes |
| [OAuthDeviceFlowAudit](OAuthDeviceFlowAudit/) | Reviews device-flow user-code and polling safeguards | Yes |
| [SecretScopeConsistencyAudit](SecretScopeConsistencyAudit/) | Compares secret access scope with required workloads | Yes |
| [CloudStorageEncryptionAudit](CloudStorageEncryptionAudit/) | Checks storage encryption defaults and key rotation | Yes |
| [MultiRegionReadinessAudit](MultiRegionReadinessAudit/) | Reviews failover region coverage and switching evidence | Yes |
| [IncidentEvidenceCompletenessAudit](IncidentEvidenceCompletenessAudit/) | Checks incident timeline, impact, and follow-up evidence | Yes |
| [APIWebhookSignatureRotationAudit](APIWebhookSignatureRotationAudit/) | Reviews webhook signing-secret age and rotation safeguards | Yes |
| [QueueConsumerConcurrencyAudit](QueueConsumerConcurrencyAudit/) | Checks queue worker concurrency and ordering limits | Yes |
| [MobileOfflineDataAudit](MobileOfflineDataAudit/) | Reviews mobile offline cache and local-data controls | Yes |
| [BuildCacheIntegrityAudit](BuildCacheIntegrityAudit/) | Checks build-cache isolation and artifact integrity controls | Yes |
| [NetworkMTUPathAudit](NetworkMTUPathAudit/) | Reviews path MTU assumptions and fragmentation evidence | Yes |
| [DataRetentionExceptionAudit](DataRetentionExceptionAudit/) | Checks retention exception approval, scope, and expiry | Yes |
| [ServiceOwnershipFreshnessAudit](ServiceOwnershipFreshnessAudit/) | Reviews service ownership records and on-call route freshness | Yes |
| [APIContentLengthAudit](APIContentLengthAudit/) | Checks API request and response content-length bounds | Yes |
| [APIAuthzMatrixAudit](APIAuthzMatrixAudit/) | Reviews route authentication and operation-level authorization | Yes |
| [OpenRedirectAudit](OpenRedirectAudit/) | Checks redirect destination and scheme validation | Yes |
| [KubernetesSecretMountAudit](KubernetesSecretMountAudit/) | Reviews workload secret mount scope and write access | Yes |
| [DatabasePoolSaturationAudit](DatabasePoolSaturationAudit/) | Checks pool utilization, waiting requests, and connection budgets | Yes |
| [DataSchemaNullabilityAudit](DataSchemaNullabilityAudit/) | Reviews required-field nullability and null-rate changes | Yes |
| [MLDriftAlertCoverageAudit](MLDriftAlertCoverageAudit/) | Checks model drift metrics, thresholds, and response alerts | Yes |
| [LLMRetrievalCitationAudit](LLMRetrievalCitationAudit/) | Reviews source citation coverage for retrieval-grounded answers | Yes |
| [PromptDataLeakageAudit](PromptDataLeakageAudit/) | Checks prompt flows for sensitive-data exposure risks | Yes |
| [CloudSnapshotPublicAccessAudit](CloudSnapshotPublicAccessAudit/) | Reviews snapshot sharing, encryption, and cleanup metadata | Yes |
| [TLSCertificateChainExpiryAudit](TLSCertificateChainExpiryAudit/) | Checks certificate expiry and chain validation evidence | Yes |
| [MobileAppTransportSecurityAudit](MobileAppTransportSecurityAudit/) | Reviews mobile cleartext and certificate-trust exceptions | Yes |
| [SAMLAssertionAudit](SAMLAssertionAudit/) | Checks SAML signature, audience, recipient, and replay validation | Yes |
| [OIDCNonceStateAudit](OIDCNonceStateAudit/) | Reviews OIDC state, nonce, and PKCE flow validation | Yes |
| [SFTPKeyAuthAudit](SFTPKeyAuthAudit/) | Checks SFTP host-key verification and key-use policy | Yes |
| [DockerBuildContextAudit](DockerBuildContextAudit/) | Reviews container build context size and secret exclusion | Yes |
| [PackageLockDriftAudit](PackageLockDriftAudit/) | Checks installed package versions against lockfile metadata | Yes |
| [BackupRestorePermissionsAudit](BackupRestorePermissionsAudit/) | Reviews restore access scope and separation of duties | Yes |
| [QueueOrderingGuaranteeAudit](QueueOrderingGuaranteeAudit/) | Checks queue partitioning and ordered processing safeguards | Yes |
| [EventSchemaEvolutionAudit](EventSchemaEvolutionAudit/) | Reviews event schema changes for consumer compatibility | Yes |
| [DataLakePartitionPruningAudit](DataLakePartitionPruningAudit/) | Checks analytics query partition filters and scan budgets | Yes |
| [APIKeyExposureScanAudit](APIKeyExposureScanAudit/) | Reviews secret-scan coverage and active findings metadata | Yes |
| [ServiceDependencySLOAudit](ServiceDependencySLOAudit/) | Compares dependency SLOs and timeouts with service requirements | Yes |
| [NetworkIngressAllowlistAudit](NetworkIngressAllowlistAudit/) | Checks ingress source scope and public admin ports | Yes |
| [KubernetesNodeDrainReadinessAudit](KubernetesNodeDrainReadinessAudit/) | Reviews node-drain disruption budgets and storage safeguards | Yes |
| [DataSubjectRequestSLAAudit](DataSubjectRequestSLAAudit/) | Checks request deadlines, ownership, and closure evidence | Yes |
| [CDNCachePurgeAudit](CDNCachePurgeAudit/) | Checks CDN purge coverage, propagation, and scope approval | Yes |
| [ServiceMeshMTLSAudit](ServiceMeshMTLSAudit/) | Checks mesh mTLS enforcement and certificate rotation | Yes |
| [SchemaDriftAudit](SchemaDriftAudit/) | Compares live table schemas with declared data-model definitions | Yes |
| [ChaosEngineeringReadinessAudit](ChaosEngineeringReadinessAudit/) | Checks chaos-experiment blast radius and rollback readiness | Yes |
| [CostAllocationTaggingAudit](CostAllocationTaggingAudit/) | Checks resource tagging completeness for cost allocation | Yes |
| [SLACreditCalculationAudit](SLACreditCalculationAudit/) | Checks SLA breach detection and credit calculation evidence | Yes |
| [ContainerImageCVEAudit](ContainerImageCVEAudit/) | Checks image vulnerability scan severity and scan freshness | Yes |
| [WAFRuleCoverageAudit](WAFRuleCoverageAudit/) | Checks WAF mode, required rule sets, and exception review | Yes |
| [LogRetentionComplianceAudit](LogRetentionComplianceAudit/) | Checks log retention duration against compliance requirements | Yes |
| [GitSecretHistoryAudit](GitSecretHistoryAudit/) | Checks git-history secret scans for rotation and remediation | Yes |
| [EmailAuthAlignmentAudit](EmailAuthAlignmentAudit/) | Checks SPF, DKIM, and DMARC alignment for a sending domain | Yes |
| [ServerlessTimeoutBudgetAudit](ServerlessTimeoutBudgetAudit/) | Checks function timeout budgets against downstream calls | Yes |
| [GPUUtilizationAudit](GPUUtilizationAudit/) | Checks GPU utilization, idle time, and OOM events | Yes |
| [DataCatalogCompletenessAudit](DataCatalogCompletenessAudit/) | Checks catalog entries for description, owner, and classification | Yes |
| [ConsentBannerAudit](ConsentBannerAudit/) | Checks cookie-consent banner default state and granularity | Yes |
| [APIVersionDeprecationHeaderAudit](APIVersionDeprecationHeaderAudit/) | Checks deprecated responses for Deprecation/Sunset headers | Yes |
| [CrossRegionBackupAudit](CrossRegionBackupAudit/) | Checks cross-region backup replication and restore testing | Yes |
| [IAMBreakGlassAudit](IAMBreakGlassAudit/) | Checks break-glass account alerting, expiry, and usage review | Yes |
| [NetworkSegmentationAudit](NetworkSegmentationAudit/) | Checks cross-zone network paths for unapproved access | Yes |
| [TLSMinVersionAudit](TLSMinVersionAudit/) | Checks minimum negotiated TLS version and weak ciphers | Yes |
| [WebhookEndpointTLSAudit](WebhookEndpointTLSAudit/) | Checks webhook destinations for TLS and certificate validation | Yes |
| [APIGatewayThrottleAudit](APIGatewayThrottleAudit/) | Checks gateway throttling for per-client fairness | Yes |
| [ServiceMeshRetryBudgetAudit](ServiceMeshRetryBudgetAudit/) | Checks mesh retry budgets and idempotency safety | Yes |
| [FeatureStoreAccessControlAudit](FeatureStoreAccessControlAudit/) | Checks feature-store consumer access against approvals | Yes |
| [ModelRegistryGovernanceAudit](ModelRegistryGovernanceAudit/) | Checks model-registry approval, lineage, and evaluation evidence | Yes |
| [ETLBatchSchedulingAudit](ETLBatchSchedulingAudit/) | Checks ETL job scheduling for overlap and dependency ordering | Yes |
| [GDPRDataMappingAudit](GDPRDataMappingAudit/) | Checks personal-data processing records for legal basis and transfers | Yes |
| [SOC2EvidenceAudit](SOC2EvidenceAudit/) | Checks SOC 2 control evidence freshness and testing completeness | Yes |
| [StaticAssetVersioningAudit](StaticAssetVersioningAudit/) | Checks static asset cache-busting and immutable cache headers | Yes |
| [APIBatchRequestAudit](APIBatchRequestAudit/) | Checks batch endpoint size limits and partial-failure reporting | Yes |
| [DatabaseConnectionLeakAudit](DatabaseConnectionLeakAudit/) | Checks connection pool metrics for leaked or long-held connections | Yes |
| [MobilePushTokenAudit](MobilePushTokenAudit/) | Checks push-token staleness and logout revocation handling | Yes |
| [KubernetesTaintTolerationAudit](KubernetesTaintTolerationAudit/) | Checks workload tolerations for overly broad node scheduling | Yes |
| [APIClientSDKVersionAudit](APIClientSDKVersionAudit/) | Checks client SDK version adoption against deprecation policy | Yes |
| [DataWarehouseCostAudit](DataWarehouseCostAudit/) | Checks warehouse compute spend against idle time and scan volume | Yes |
| [WebhookRateLimitAudit](WebhookRateLimitAudit/) | Checks outbound webhook rate limits and receiver backoff handling | Yes |
| [ContainerNonRootUserAudit](ContainerNonRootUserAudit/) | Checks containers for root-user execution and privilege escalation | Yes |
| [APICursorStabilityAudit](APICursorStabilityAudit/) | Checks cursor pagination stability under concurrent writes | Yes |
| [BackupKeyEscrowAudit](BackupKeyEscrowAudit/) | Checks backup-encryption key escrow access and logging | Yes |
| [DatabaseReadReplicaConsistencyAudit](DatabaseReadReplicaConsistencyAudit/) | Checks replica lag against read-after-write consistency needs | Yes |
| [LoadTestCoverageAudit](LoadTestCoverageAudit/) | Checks load-test recency and coverage against peak-traffic targets | Yes |
| [ThirdPartyScriptIntegrityAudit](ThirdPartyScriptIntegrityAudit/) | Checks third-party scripts for subresource integrity hashes | Yes |
| [ContainerPrivilegedModeAudit](ContainerPrivilegedModeAudit/) | Checks containers for privileged mode and host-namespace sharing | Yes |
| [SessionFixationAudit](SessionFixationAudit/) | Checks session-ID rotation on login and privilege change | Yes |
| [APIRequestIDPropagationAudit](APIRequestIDPropagationAudit/) | Checks request-ID propagation across service hops | Yes |
| [GraphQLPersistedQueryAudit](GraphQLPersistedQueryAudit/) | Checks persisted-query allowlisting and introspection exposure | Yes |
| [APIFieldMaskAudit](APIFieldMaskAudit/) | Checks field-mask defaults for sensitive-field over-fetching | Yes |
| [DatabaseShardRebalanceAudit](DatabaseShardRebalanceAudit/) | Checks shard size and traffic skew and rebalance throttling | Yes |
| [KubernetesPodAntiAffinityAudit](KubernetesPodAntiAffinityAudit/) | Checks pod anti-affinity and zone spread for critical workloads | Yes |
| [MobileAppLinkVerificationAudit](MobileAppLinkVerificationAudit/) | Checks universal/app-link domain verification against hijacking | Yes |
| [CloudCostBudgetAlertAudit](CloudCostBudgetAlertAudit/) | Checks cost-budget alert thresholds, recipients, and forecasts | Yes |
| [WebhookDeadLetterAudit](WebhookDeadLetterAudit/) | Checks webhook dead-letter storage, alerting, and backlog age | Yes |
| [ContainerBaseImageFreshnessAudit](ContainerBaseImageFreshnessAudit/) | Checks base-image age, digest pinning, and patch currency | Yes |
| [APIVersionNegotiationAudit](APIVersionNegotiationAudit/) | Checks explicit version opt-in and safe default behavior | Yes |
| [DataExportEncryptionAudit](DataExportEncryptionAudit/) | Checks data-export encryption and secure key/transfer handling | Yes |
| [BackupCatalogCompletenessAudit](BackupCatalogCompletenessAudit/) | Checks backup catalog for untracked stores and missing schedules | Yes |
| [ServiceCircuitBreakerFallbackAudit](ServiceCircuitBreakerFallbackAudit/) | Checks circuit-breaker fallback safety and staleness signaling | Yes |
| [SearchQueryLoggingPrivacyAudit](SearchQueryLoggingPrivacyAudit/) | Checks search-query logs for PII redaction and retention limits | Yes |
| [FeatureExperimentSampleRatioAudit](FeatureExperimentSampleRatioAudit/) | Checks A/B sample-ratio mismatch and experiment duration | Yes |
| [LLMContextWindowBudgetAudit](LLMContextWindowBudgetAudit/) | Checks prompt token budgets against model context limits | Yes |
| [TokenRevocationPropagationAudit](TokenRevocationPropagationAudit/) | Checks revoked-token propagation speed across validators | Yes |
| [NetworkProxyAllowlistAudit](NetworkProxyAllowlistAudit/) | Checks outbound proxy allowlist scope and staleness | Yes |
| [DatabaseDeadlockRetryAudit](DatabaseDeadlockRetryAudit/) | Checks deadlock retry bounds, backoff, and deadlock rate | Yes |
| [APIResponseSchemaValidationAudit](APIResponseSchemaValidationAudit/) | Checks responses are validated against a declared schema | Yes |
| [KubernetesLivenessProbeAudit](KubernetesLivenessProbeAudit/) | Checks liveness probes for restart-loop and startup-race risk | Yes |
| [DatabaseSequenceExhaustionAudit](DatabaseSequenceExhaustionAudit/) | Checks primary-key sequence exhaustion against data-type range | Yes |
| [MobileAppStoreReviewPermissionAudit](MobileAppStoreReviewPermissionAudit/) | Checks requested app permissions against declared purpose | Yes |
| [CloudNATGatewayAudit](CloudNATGatewayAudit/) | Checks NAT gateway port capacity and redundancy | Yes |
| [WebhookPayloadSizeAudit](WebhookPayloadSizeAudit/) | Checks webhook payload size against receiver limits | Yes |
| [ContainerSBOMAttachmentAudit](ContainerSBOMAttachmentAudit/) | Checks images for attached, signed, current SBOM attestations | Yes |
| [APIBackwardCompatibilityTestAudit](APIBackwardCompatibilityTestAudit/) | Checks releases for automated backward-compatibility testing | Yes |
| [DataMaskingCoverageAudit](DataMaskingCoverageAudit/) | Checks non-production environments for sensitive-field masking | Yes |
| [BackupVerificationChecksumAudit](BackupVerificationChecksumAudit/) | Checks backups for write-time checksums and restore verification | Yes |
| [ServiceMeshTrafficSplitAudit](ServiceMeshTrafficSplitAudit/) | Checks weighted traffic splits and canary rollback triggers | Yes |
| [SearchAutocompleteDataLeakAudit](SearchAutocompleteDataLeakAudit/) | Checks autocomplete for cross-user and privileged data leakage | Yes |
| [FeatureFlagKillSwitchLatencyAudit](FeatureFlagKillSwitchLatencyAudit/) | Checks kill-switch propagation latency and test evidence | Yes |
| [LLMPromptInjectionDefenseAudit](LLMPromptInjectionDefenseAudit/) | Checks pipelines for prompt-injection defenses on untrusted input | Yes |
| [TokenAudienceValidationAudit](TokenAudienceValidationAudit/) | Checks services validate token audience to block cross-service replay | Yes |
| [NetworkDNSResolverFailoverAudit](NetworkDNSResolverFailoverAudit/) | Checks DNS resolver redundancy and failover testing | Yes |
| [DatabaseLongRunningQueryAudit](DatabaseLongRunningQueryAudit/) | Checks long-running queries for timeouts and lock contention | Yes |
| [APIClientErrorRetryStormAudit](APIClientErrorRetryStormAudit/) | Checks client retry logic for storm risk during outages | Yes |
| [ServerlessConcurrencyLimitAudit](ServerlessConcurrencyLimitAudit/) | Checks function concurrency limits against downstream capacity | Yes |
| [APIHATEOASLinkAudit](APIHATEOASLinkAudit/) | Checks hypermedia action links for validity and signing | Yes |
| [KubernetesConfigMapDriftAudit](KubernetesConfigMapDriftAudit/) | Checks live ConfigMap values against declared manifest source | Yes |
| [DatabaseForeignKeyIntegrityAudit](DatabaseForeignKeyIntegrityAudit/) | Checks foreign-key enforcement and orphaned-row risk | Yes |
| [MobileCrashReportingPrivacyAudit](MobileCrashReportingPrivacyAudit/) | Checks crash reports for personal data before vendor transmission | Yes |
| [CloudLoadBalancerHealthCheckAudit](CloudLoadBalancerHealthCheckAudit/) | Checks health-check configuration for false-positive ejection risk | Yes |
| [WebhookEventOrderingAudit](WebhookEventOrderingAudit/) | Checks webhook delivery ordering guarantees and reorder handling | Yes |
| [ContainerLayerCacheAudit](ContainerLayerCacheAudit/) | Checks build layer ordering for cache inefficiency and secret leakage | Yes |
| [APIThrottleResponseHeaderAudit](APIThrottleResponseHeaderAudit/) | Checks rate-limited responses for standard throttle headers | Yes |
| [DataPipelineLineageGapAudit](DataPipelineLineageGapAudit/) | Checks ETL stages for lineage-tracking gaps on output datasets | Yes |
| [BackupRetentionLegalHoldAudit](BackupRetentionLegalHoldAudit/) | Checks legal-hold backups are excluded from scheduled deletion | Yes |
| [ServiceMeshOutlierDetectionAudit](ServiceMeshOutlierDetectionAudit/) | Checks outlier ejection thresholds and full-outage risk | Yes |
| [SearchRankingBiasAudit](SearchRankingBiasAudit/) | Checks search ranking for source dominance and sponsorship disclosure | Yes |
| [FeatureFlagDependencyAudit](FeatureFlagDependencyAudit/) | Checks feature-flag dependency chains for cycles and safe ordering | Yes |
| [LLMHallucinationGuardrailAudit](LLMHallucinationGuardrailAudit/) | Checks answer pipelines for groundedness and uncertainty signaling | Yes |
| [TokenBindingAudit](TokenBindingAudit/) | Checks bearer tokens for device/client binding against replay | Yes |
| [NetworkBGPRouteLeakAudit](NetworkBGPRouteLeakAudit/) | Checks BGP advertisements for internal-prefix leaks to peers | Yes |
| [DatabaseConnectionStringExposureAudit](DatabaseConnectionStringExposureAudit/) | Checks for plaintext connection strings in source, logs, or config | Yes |
| [APIGraphQLDepthLimitAudit](APIGraphQLDepthLimitAudit/) | Checks GraphQL schemas for query-depth and field-count limits | Yes |
| [ServerlessVendorLockinAudit](ServerlessVendorLockinAudit/) | Checks serverless services for proprietary migration-blocking coupling | Yes |
| [ContainerResourceLimitEnforcementAudit](ContainerResourceLimitEnforcementAudit/) | Checks namespaces for default resource limits and quotas | Yes |
| [MobileDeviceAttestationAudit](MobileDeviceAttestationAudit/) | Checks sensitive operations for device-attestation enforcement | Yes |
| [ContainerImageSignatureExpiryAudit](ContainerImageSignatureExpiryAudit/) | Checks container image signing certificates for expiry and missing verification | Yes |
| [APISchemaVersionSkewAudit](APISchemaVersionSkewAudit/) | Detects schema version skew between API producers and consumers | Yes |
| [CDNCacheInvalidationAudit](CDNCacheInvalidationAudit/) | Audits CDN cache invalidation coverage and propagation delay | Yes |
| [DatabaseIndexBloatAudit](DatabaseIndexBloatAudit/) | Flags database indexes with excessive bloat ratio | Yes |
| [KubernetesPodDisruptionBudgetAudit](KubernetesPodDisruptionBudgetAudit/) | Checks Kubernetes workloads for missing PodDisruptionBudgets | Yes |
| [MobileAppPermissionCreepAudit](MobileAppPermissionCreepAudit/) | Audits mobile app permission requests for scope creep | Yes |
| [CloudCostAnomalyAudit](CloudCostAnomalyAudit/) | Detects anomalous cloud spend spikes relative to baselines | Yes |
| [WebhookRetryStormAudit](WebhookRetryStormAudit/) | Flags webhook delivery configurations prone to retry storms | Yes |
| [APIRateLimitBypassAudit](APIRateLimitBypassAudit/) | Detects API endpoints where rate limiting can be bypassed | Yes |
| [DataPipelineSchemaDriftAudit](DataPipelineSchemaDriftAudit/) | Flags pipelines where upstream schema drift is not caught | Yes |
| [BackupEncryptionKeyRotationAudit](BackupEncryptionKeyRotationAudit/) | Checks backup encryption keys for overdue rotation | Yes |
| [ServiceMeshMTLSCoverageAudit](ServiceMeshMTLSCoverageAudit/) | Audits service mesh traffic for gaps in mTLS coverage | Yes |
| [SearchIndexFreshnessAudit](SearchIndexFreshnessAudit/) | Flags search indexes with stale documents beyond acceptable lag | Yes |
| [FeatureFlagKillSwitchAudit](FeatureFlagKillSwitchAudit/) | Checks that risky feature flags have a tested kill switch | Yes |
| [LLMPromptInjectionAudit](LLMPromptInjectionAudit/) | Flags LLM pipelines lacking isolation of untrusted content | Yes |
| [TokenRevocationLatencyAudit](TokenRevocationLatencyAudit/) | Measures revoked-token propagation delay in validation caches | Yes |
| [NetworkDNSZoneTransferAudit](NetworkDNSZoneTransferAudit/) | Checks DNS servers for unrestricted zone transfer exposure | Yes |
| [DatabaseQueryTimeoutAudit](DatabaseQueryTimeoutAudit/) | Flags database queries with no statement timeout | Yes |
| [APIVersionDeprecationAudit](APIVersionDeprecationAudit/) | Audits deprecated API versions still receiving traffic | Yes |
| [APIIdempotencyKeyReuseAudit](APIIdempotencyKeyReuseAudit/) | Flags idempotency keys reused across different request bodies | Yes |
| [CloudStorageBucketVersioningAudit](CloudStorageBucketVersioningAudit/) | Checks cloud storage buckets for disabled versioning | Yes |
| [ContainerSeccompProfileAudit](ContainerSeccompProfileAudit/) | Audits containers for missing or permissive seccomp profiles | Yes |
| [DatabaseReplicationLagAlertAudit](DatabaseReplicationLagAlertAudit/) | Checks replication lag has alerting and acceptable bounds | Yes |
| [KubernetesNetworkPolicyGapAudit](KubernetesNetworkPolicyGapAudit/) | Flags namespaces with no default-deny NetworkPolicy | Yes |
| [MobileScreenRecordingDetectionAudit](MobileScreenRecordingDetectionAudit/) | Checks apps detect screen recording during sensitive display | Yes |
| [ServerlessColdStartBudgetAudit](ServerlessColdStartBudgetAudit/) | Flags functions whose cold-start latency exceeds budget | Yes |
| [WebAppCSPReportOnlyAudit](WebAppCSPReportOnlyAudit/) | Flags apps stuck in CSP report-only mode without enforcement | Yes |
| [APIBulkExportThrottleAudit](APIBulkExportThrottleAudit/) | Checks bulk export endpoints for row-count throttling | Yes |
| [DataWarehousePIIColumnTagAudit](DataWarehousePIIColumnTagAudit/) | Flags untagged PII columns in data warehouse tables | Yes |
| [BackupChecksumVerificationAudit](BackupChecksumVerificationAudit/) | Checks backups have post-write checksum verification | Yes |
| [ServiceMeshCircuitBreakerTuningAudit](ServiceMeshCircuitBreakerTuningAudit/) | Audits mesh circuit breaker thresholds for permissive defaults | Yes |
| [SearchAutocompleteInjectionAudit](SearchAutocompleteInjectionAudit/) | Flags autocomplete endpoints reflecting unsanitized input | Yes |
| [FeatureFlagStaleCleanupAudit](FeatureFlagStaleCleanupAudit/) | Flags fully-rolled-out flags overdue for code cleanup | Yes |
| [LLMContextWindowOverflowAudit](LLMContextWindowOverflowAudit/) | Flags LLM requests that silently truncate overflowing context | Yes |
| [TokenAudienceMismatchAudit](TokenAudienceMismatchAudit/) | Flags tokens whose audience claim mismatches the service | Yes |
| [NetworkEgressAllowlistAudit](NetworkEgressAllowlistAudit/) | Flags workloads with unrestricted outbound egress | Yes |
| [APIResponseCachePoisoningAudit](APIResponseCachePoisoningAudit/) | Flags endpoints at risk of cache poisoning from unkeyed inputs | Yes |
| [CloudIAMUnusedRoleAudit](CloudIAMUnusedRoleAudit/) | Flags IAM roles unused for an extended period | Yes |
| [ContainerRootlessRuntimeAudit](ContainerRootlessRuntimeAudit/) | Checks containers run under a rootless runtime configuration | Yes |
| [DatabaseLongRunningTransactionAudit](DatabaseLongRunningTransactionAudit/) | Flags transactions open longer than acceptable | Yes |
| [KubernetesAdmissionWebhookTimeoutAudit](KubernetesAdmissionWebhookTimeoutAudit/) | Flags admission webhooks risking cluster-wide blocking | Yes |
| [MobileAppClipboardLeakAudit](MobileAppClipboardLeakAudit/) | Flags apps copying sensitive data to clipboard without expiry | Yes |
| [ServerlessEventSourceThrottleAudit](ServerlessEventSourceThrottleAudit/) | Flags event source mappings lacking concurrency throttles | Yes |
| [WebAppSubresourceIntegrityAudit](WebAppSubresourceIntegrityAudit/) | Flags pages loading third-party scripts without SRI hashes | Yes |
| [APIPaginationCursorTamperAudit](APIPaginationCursorTamperAudit/) | Flags paginated endpoints with unsigned, tamperable cursors | Yes |
| [DataLakeAccessLoggingAudit](DataLakeAccessLoggingAudit/) | Flags data lakes with object-level access logging disabled | Yes |
| [BackupCrossRegionReplicationAudit](BackupCrossRegionReplicationAudit/) | Flags backups without cross-region replication | Yes |
| [ServiceMeshTrafficMirroringAudit](ServiceMeshTrafficMirroringAudit/) | Flags traffic mirroring that forwards unsanitized prod payloads | Yes |
| [SearchRelevanceFeedbackLoopAudit](SearchRelevanceFeedbackLoopAudit/) | Flags ranking systems training on clicks without bias correction | Yes |
| [FeatureFlagExperimentBiasAudit](FeatureFlagExperimentBiasAudit/) | Flags experiments with sample-ratio mismatch or bad randomization | Yes |
| [LLMToolCallValidationAudit](LLMToolCallValidationAudit/) | Flags agent pipelines executing tool calls without schema validation | Yes |
| [TokenReplayWindowAudit](TokenReplayWindowAudit/) | Flags tokens with a replay window too large for their validity | Yes |
| [NetworkASNReputationAudit](NetworkASNReputationAudit/) | Flags inbound connections from low-reputation ASNs that bypass blocking | Yes |
| [DatabaseColumnEncryptionCoverageAudit](DatabaseColumnEncryptionCoverageAudit/) | Flags sensitive columns not covered by column-level encryption | Yes |
| [APIConsumerVersionSkewAudit](APIConsumerVersionSkewAudit/) | Flags consumers pinned to deprecated client versions | Yes |
| [APIRequestSmugglingAudit](APIRequestSmugglingAudit/) | Flags endpoints vulnerable to request smuggling | Yes |
| [CloudSnapshotEncryptionAudit](CloudSnapshotEncryptionAudit/) | Flags unencrypted or stale-key disk snapshots | Yes |
| [ContainerCapabilityDropAudit](ContainerCapabilityDropAudit/) | Checks containers drop unnecessary Linux capabilities | Yes |
| [DatabasePartitionPruningAudit](DatabasePartitionPruningAudit/) | Flags queries on partitioned tables that skip pruning | Yes |
| [KubernetesSecretRotationAudit](KubernetesSecretRotationAudit/) | Flags secrets overdue for rotation with no automation | Yes |
| [MobileAppRootDetectionAudit](MobileAppRootDetectionAudit/) | Checks apps detect rooted or jailbroken devices | Yes |
| [ServerlessIAMOverPermissionAudit](ServerlessIAMOverPermissionAudit/) | Flags function roles granting broader permissions than used | Yes |
| [WebAppClickjackingAudit](WebAppClickjackingAudit/) | Flags pages missing frame-busting headers | Yes |
| [APIBatchRequestLimitAudit](APIBatchRequestLimitAudit/) | Flags batch endpoints with no per-request operation cap | Yes |
| [DataExportAuditTrailAudit](DataExportAuditTrailAudit/) | Flags data exports leaving no audit trail | Yes |
| [BackupWriteOnceStorageAudit](BackupWriteOnceStorageAudit/) | Flags backups stored on mutable rather than WORM storage | Yes |
| [ServiceMeshZoneAffinityAudit](ServiceMeshZoneAffinityAudit/) | Flags mesh routing that ignores availability-zone locality | Yes |
| [SearchQueryPIIRedactionAudit](SearchQueryPIIRedactionAudit/) | Flags query logging that stores raw queries without PII redaction | Yes |
| [FeatureFlagTargetingLeakAudit](FeatureFlagTargetingLeakAudit/) | Flags targeting rules exposing internal segment names to clients | Yes |
| [LLMSystemPromptLeakAudit](LLMSystemPromptLeakAudit/) | Flags LLM apps where the system prompt can be extracted | Yes |
| [TokenScopeEscalationAudit](TokenScopeEscalationAudit/) | Flags issuance flows allowing scope escalation beyond registration | Yes |
| [NetworkVPNSplitTunnelAudit](NetworkVPNSplitTunnelAudit/) | Flags split-tunnel VPNs routing corporate traffic outside the tunnel | Yes |
| [DatabaseSchemaMigrationLockAudit](DatabaseSchemaMigrationLockAudit/) | Flags migrations taking exclusive locks on large tables | Yes |
| [APIClientCertRotationAudit](APIClientCertRotationAudit/) | Flags mTLS client certs nearing expiry with no auto-renewal | Yes |
| [CloudFunctionColdPathAudit](CloudFunctionColdPathAudit/) | Flags untested error paths with zero production invocations | Yes |
| [APIGatewayAuthBypassAudit](APIGatewayAuthBypassAudit/) | Flags routes where services bypass gateway authentication | Yes |
| [CloudLoadBalancerTLSVersionAudit](CloudLoadBalancerTLSVersionAudit/) | Flags load balancers permitting deprecated TLS versions | Yes |
| [ContainerImageProvenanceAudit](ContainerImageProvenanceAudit/) | Flags images with no verifiable build provenance attestation | Yes |
| [DatabaseVacuumSchedulingAudit](DatabaseVacuumSchedulingAudit/) | Flags tables with autovacuum disabled or badly tuned | Yes |
| [KubernetesHorizontalAutoscalerThrashAudit](KubernetesHorizontalAutoscalerThrashAudit/) | Flags HPAs with scaling thresholds causing thrashing | Yes |
| [MobileAppDeepLinkValidationAudit](MobileAppDeepLinkValidationAudit/) | Flags apps handling deep links without origin validation | Yes |
| [ServerlessDeadLetterQueueAudit](ServerlessDeadLetterQueueAudit/) | Flags async functions with no dead-letter queue | Yes |
| [WebAppFormAutocompleteAudit](WebAppFormAutocompleteAudit/) | Flags forms allowing autocomplete on sensitive fields | Yes |
| [APISortParameterInjectionAudit](APISortParameterInjectionAudit/) | Flags endpoints passing client sort params into ORDER BY | Yes |
| [DataRetentionPolicyEnforcementAudit](DataRetentionPolicyEnforcementAudit/) | Flags retention policies not enforced by automated deletion | Yes |
| [BackupRecoveryTimeObjectiveAudit](BackupRecoveryTimeObjectiveAudit/) | Flags restores whose measured time exceeds the RTO | Yes |
| [ServiceMeshHeaderPropagationAudit](ServiceMeshHeaderPropagationAudit/) | Flags services failing to propagate tracing headers | Yes |
| [SearchQueryRateLimitAudit](SearchQueryRateLimitAudit/) | Flags search endpoints with no per-client rate limiting | Yes |
| [FeatureFlagDefaultValueAudit](FeatureFlagDefaultValueAudit/) | Flags flags whose outage fallback differs from the safe default | Yes |
| [LLMOutputSchemaDriftAudit](LLMOutputSchemaDriftAudit/) | Flags LLM output drifting from expected schema undetected | Yes |
| [TokenIntrospectionCachingAudit](TokenIntrospectionCachingAudit/) | Flags introspection caches outliving the token's own TTL | Yes |
| [NetworkPortScanDetectionAudit](NetworkPortScanDetectionAudit/) | Flags networks with no port-scan detection enabled | Yes |
| [DatabaseConnectionPoolExhaustionAudit](DatabaseConnectionPoolExhaustionAudit/) | Flags connection pools near exhaustion with no backpressure | Yes |
| [APIWebhookSignatureAudit](APIWebhookSignatureAudit/) | Flags outbound webhooks delivered without a signature | Yes |
| [CloudResourceTaggingAudit](CloudResourceTaggingAudit/) | Flags resources missing required ownership/cost-center tags | Yes |
| [ContainerImageSizeAudit](ContainerImageSizeAudit/) | Flags images exceeding a recommended size budget | Yes |
| [APIFieldLevelAuthorizationAudit](APIFieldLevelAuthorizationAudit/) | Flags endpoints lacking field-level authorization checks | Yes |
| [CloudKMSGrantExpiryAudit](CloudKMSGrantExpiryAudit/) | Flags KMS grants with no expiry, leaving indefinite access | Yes |
| [ContainerLivenessProbeMisconfigAudit](ContainerLivenessProbeMisconfigAudit/) | Flags liveness probes that restart on transient slowness | Yes |
| [DatabaseReadAfterWriteConsistencyAudit](DatabaseReadAfterWriteConsistencyAudit/) | Flags replica reads after writes with no consistency guarantee | Yes |
| [KubernetesServiceAccountTokenMountAudit](KubernetesServiceAccountTokenMountAudit/) | Flags pods auto-mounting unused service account tokens | Yes |
| [MobileAppOTAUpdateIntegrityAudit](MobileAppOTAUpdateIntegrityAudit/) | Flags OTA updates applied without signature verification | Yes |
| [ServerlessLayerVersionPinningAudit](ServerlessLayerVersionPinningAudit/) | Flags functions referencing layers by mutable alias | Yes |
| [WebAppReferrerPolicyAudit](WebAppReferrerPolicyAudit/) | Flags pages with no Referrer-Policy header | Yes |
| [APIErrorMessageInformationLeakAudit](APIErrorMessageInformationLeakAudit/) | Flags endpoints returning raw stack traces to clients | Yes |
| [DataAnonymizationReversibilityAudit](DataAnonymizationReversibilityAudit/) | Flags anonymization methods vulnerable to re-identification | Yes |
| [BackupStorageAccessKeyRotationAudit](BackupStorageAccessKeyRotationAudit/) | Flags static backup storage keys overdue for rotation | Yes |
| [ServiceMeshFaultInjectionTestAudit](ServiceMeshFaultInjectionTestAudit/) | Flags critical services never fault-injection tested | Yes |
| [SearchIndexAccessControlAudit](SearchIndexAccessControlAudit/) | Flags multi-tenant indexes with no document-level filtering | Yes |
| [FeatureFlagMultiTenantIsolationAudit](FeatureFlagMultiTenantIsolationAudit/) | Flags per-tenant flags evaluated globally | Yes |
| [LLMFunctionCallingPrivilegeAudit](LLMFunctionCallingPrivilegeAudit/) | Flags agents with tool access beyond their task's needs | Yes |
| [TokenBindingDeviceMismatchAudit](TokenBindingDeviceMismatchAudit/) | Flags tokens used from a device different from where issued | Yes |
| [NetworkAnycastFailoverAudit](NetworkAnycastFailoverAudit/) | Flags anycast services with no verified failover path | Yes |
| [APIConditionalRequestAudit](APIConditionalRequestAudit/) | Flags endpoints lacking ETag conditional request support | Yes |
| [CloudNATGatewayScalingAudit](CloudNATGatewayScalingAudit/) | Flags NAT gateways nearing port-allocation exhaustion | Yes |
| [ContainerSBOMFreshnessAudit](ContainerSBOMFreshnessAudit/) | Flags images with a stale or missing SBOM | Yes |
| [DatabaseStatisticsStalenessAudit](DatabaseStatisticsStalenessAudit/) | Flags tables with stale query-planner statistics | Yes |
| [KubernetesCRDVersionSkewAudit](KubernetesCRDVersionSkewAudit/) | Flags deprecated CRD versions with no conversion webhook | Yes |
| [MobileAppBackgroundRefreshLeakAudit](MobileAppBackgroundRefreshLeakAudit/) | Flags background refresh continuing after logout | Yes |
| [ServerlessProvisionedConcurrencyWasteAudit](ServerlessProvisionedConcurrencyWasteAudit/) | Flags provisioned concurrency far above peak usage | Yes |
| [WebAppCORSWildcardAudit](WebAppCORSWildcardAudit/) | Flags wildcard CORS origin combined with credentials | Yes |
| [APIGraphQLBatchingAbuseAudit](APIGraphQLBatchingAbuseAudit/) | Flags GraphQL endpoints with unbounded query batching | Yes |
| [DataShareExternalPartyAudit](DataShareExternalPartyAudit/) | Flags external data shares with no signed DPA | Yes |
| [BackupTestRestoreAutomationAudit](BackupTestRestoreAutomationAudit/) | Flags backups relying on manual rather than automated restore tests | Yes |
| [ServiceMeshCanaryRollbackAudit](ServiceMeshCanaryRollbackAudit/) | Flags canary deployments with no automated rollback trigger | Yes |
| [SearchTypoToleranceAbuseAudit](SearchTypoToleranceAbuseAudit/) | Flags fuzzy search that can enumerate restricted terms | Yes |
| [FeatureFlagApprovalWorkflowAudit](FeatureFlagApprovalWorkflowAudit/) | Flags high-risk flags togglable without approval | Yes |
| [LLMEmbeddingPoisoningAudit](LLMEmbeddingPoisoningAudit/) | Flags RAG pipelines indexing unmoderated user content | Yes |
| [TokenRefreshRaceConditionAudit](TokenRefreshRaceConditionAudit/) | Flags concurrent requests racing independent token refreshes | Yes |
| [NetworkQoSPrioritizationAudit](NetworkQoSPrioritizationAudit/) | Flags mixed traffic with no QoS prioritization | Yes |
| [DatabaseShardRebalancingAudit](DatabaseShardRebalancingAudit/) | Flags sharded clusters with skew and no auto-rebalancing | Yes |
| [APIRequestCollapsingAudit](APIRequestCollapsingAudit/) | Flags expensive endpoints with no request collapsing | Yes |
| [APIDeprecatedCipherSuiteAudit](APIDeprecatedCipherSuiteAudit/) | Flags endpoints negotiating deprecated TLS cipher suites | Yes |
| [CloudVPCPeeringTransitAudit](CloudVPCPeeringTransitAudit/) | Flags VPC peering allowing unreviewed transitive routing | Yes |
| [ContainerInitContainerFailureAudit](ContainerInitContainerFailureAudit/) | Flags init container failures that don't block the main container | Yes |
| [DatabaseSerialColumnWraparoundAudit](DatabaseSerialColumnWraparoundAudit/) | Flags serial columns nearing their integer type's max value | Yes |
| [KubernetesResourceQuotaBypassAudit](KubernetesResourceQuotaBypassAudit/) | Flags ResourceQuotas bypassable via missing pod requests | Yes |
| [MobileAppSSLPinningBypassAudit](MobileAppSSLPinningBypassAudit/) | Flags cert pinning that only checks the leaf certificate | Yes |
| [ServerlessEnvironmentVariableSecretAudit](ServerlessEnvironmentVariableSecretAudit/) | Flags secrets stored as plaintext environment variables | Yes |
| [WebAppMixedContentAudit](WebAppMixedContentAudit/) | Flags HTTPS pages loading active content over HTTP | Yes |
| [APIQueryParamInjectionAudit](APIQueryParamInjectionAudit/) | Flags query params interpolated into shell commands or paths | Yes |
| [DataLineageProvenanceGapAudit](DataLineageProvenanceGapAudit/) | Flags derived datasets with no recorded lineage | Yes |
| [BackupSnapshotLifecycleAudit](BackupSnapshotLifecycleAudit/) | Flags snapshots with no lifecycle policy to expire old copies | Yes |
| [ServiceMeshJWTValidationAudit](ServiceMeshJWTValidationAudit/) | Flags JWT validation that doesn't pin an expected issuer | Yes |
| [SearchResultCacheStalenessAudit](SearchResultCacheStalenessAudit/) | Flags cache TTLs longer than the index update interval | Yes |
| [FeatureFlagRolloutVelocityAudit](FeatureFlagRolloutVelocityAudit/) | Flags rollouts jumping straight to 100% without staged steps | Yes |
| [LLMRetrievalChunkLeakageAudit](LLMRetrievalChunkLeakageAudit/) | Flags RAG retrieval that can leak unauthorized document chunks | Yes |
| [TokenClockSkewToleranceAudit](TokenClockSkewToleranceAudit/) | Flags validators with clock skew tolerance set too loosely | Yes |
| [NetworkLoadBalancerStickySessionAudit](NetworkLoadBalancerStickySessionAudit/) | Flags sticky sessions keyed on a predictable cookie value | Yes |
| [DatabaseTriggerCascadeAudit](DatabaseTriggerCascadeAudit/) | Flags triggers that can cascade with no depth limit | Yes |
| [APIContentNegotiationFallbackAudit](APIContentNegotiationFallbackAudit/) | Flags endpoints silently falling back on unrecognized Accept headers | Yes |
| [CloudBillingAlertCoverageAudit](CloudBillingAlertCoverageAudit/) | Flags cost centers with no billing anomaly alert coverage | Yes |
| [APIMassAssignmentAudit](APIMassAssignmentAudit/) | Flags endpoints vulnerable to mass assignment of protected fields | Yes |
| [CloudSecretsManagerAccessLogAudit](CloudSecretsManagerAccessLogAudit/) | Flags secrets with no access logging enabled | Yes |
| [ContainerReadOnlyRootFilesystemAudit](ContainerReadOnlyRootFilesystemAudit/) | Flags containers with an unnecessarily writable root filesystem | Yes |
| [DatabaseOrphanedForeignKeyAudit](DatabaseOrphanedForeignKeyAudit/) | Flags rows whose foreign key no longer resolves to a parent | Yes |
| [KubernetesEphemeralStorageQuotaAudit](KubernetesEphemeralStorageQuotaAudit/) | Flags pods with no ephemeral storage limit | Yes |
| [MobileAppInterProcessCommunicationAudit](MobileAppInterProcessCommunicationAudit/) | Flags exported components with no IPC permission checks | Yes |
| [ServerlessAPIGatewayThrottlingAudit](ServerlessAPIGatewayThrottlingAudit/) | Flags gateway routes with no throttling in front of functions | Yes |
| [WebAppSessionFixationAudit](WebAppSessionFixationAudit/) | Flags apps that don't rotate session IDs on login | Yes |
| [APIResourceExhaustionAudit](APIResourceExhaustionAudit/) | Flags endpoints accepting unbounded array/nested input sizes | Yes |
| [DataCatalogSensitivityLabelAudit](DataCatalogSensitivityLabelAudit/) | Flags sensitive assets with no sensitivity label applied | Yes |
| [BackupMultiRegionConsistencyAudit](BackupMultiRegionConsistencyAudit/) | Flags multi-region backup copies with diverged checksums | Yes |
| [ServiceMeshRateLimitPropagationAudit](ServiceMeshRateLimitPropagationAudit/) | Flags edge rate limits not propagated to internal callers | Yes |
| [SearchQueryCostBudgetAudit](SearchQueryCostBudgetAudit/) | Flags queries with no estimated-cost cutoff | Yes |
| [FeatureFlagTelemetryGapAudit](FeatureFlagTelemetryGapAudit/) | Flags flags with no telemetry tied to their variants | Yes |
| [LLMAgentLoopDetectionAudit](LLMAgentLoopDetectionAudit/) | Flags agents with no detection for repeating actions in a loop | Yes |
| [TokenStorageClientSideAudit](TokenStorageClientSideAudit/) | Flags auth tokens stored in localStorage instead of HttpOnly cookies | Yes |
| [NetworkFirewallRuleShadowingAudit](NetworkFirewallRuleShadowingAudit/) | Flags firewall rules shadowed by an earlier broader rule | Yes |
| [DatabasePreparedStatementCacheAudit](DatabasePreparedStatementCacheAudit/) | Flags connection pools with prepared statement caching disabled | Yes |
| [GraphQLDepthLimitAudit](GraphQLDepthLimitAudit/) | Flags GraphQL endpoints with no maximum query depth | Yes |
| [CacheStampedeProtectionAudit](CacheStampedeProtectionAudit/) | Flags high-concurrency caches with no stampede protection | Yes |
| [WebhookSignatureVerificationAudit](WebhookSignatureVerificationAudit/) | Flags webhook receivers that don't verify HMAC signatures | Yes |
| [DataPipelineSchemaDriftAudit](DataPipelineSchemaDriftAudit/) | Flags pipeline stages with no input schema validation | Yes |
| [EdgeFunctionColdStartAudit](EdgeFunctionColdStartAudit/) | Flags serverless functions with slow, unmitigated cold starts | Yes |
| [MessageQueuePoisonMessageAudit](MessageQueuePoisonMessageAudit/) | Flags consumers with no DLQ or max-retry limit | Yes |
| [CertificateTransparencyMonitoringAudit](CertificateTransparencyMonitoringAudit/) | Flags domains with no CT log monitoring or CAA record | Yes |
| [DNSZoneTransferExposureAudit](DNSZoneTransferExposureAudit/) | Flags DNS servers allowing unrestricted zone transfer | Yes |
| [ContainerImageProvenanceAudit](ContainerImageProvenanceAudit/) | Flags deployments that don't verify signed image provenance | Yes |
| [APIVersionDeprecationAudit](APIVersionDeprecationAudit/) | Flags deprecated endpoints with no Sunset header or deadline | Yes |
| [DatabaseReplicationLagAudit](DatabaseReplicationLagAudit/) | Flags read replicas with no replication-lag monitoring | Yes |
| [LoadBalancerHealthCheckAudit](LoadBalancerHealthCheckAudit/) | Flags load balancers with shallow TCP-only health checks | Yes |
| [ServiceAccountKeyRotationAudit](ServiceAccountKeyRotationAudit/) | Flags service account keys with no rotation policy | Yes |
| [CDNCacheKeyInjectionAudit](CDNCacheKeyInjectionAudit/) | Flags CDN cache keys built from unvalidated headers/params | Yes |
| [FeatureFlagKillSwitchAudit](FeatureFlagKillSwitchAudit/) | Flags critical features with no remote kill switch | Yes |
| [SearchIndexStalenessAudit](SearchIndexStalenessAudit/) | Flags search indexes with no staleness monitoring or SLA | Yes |
| [LogPIIRedactionAudit](LogPIIRedactionAudit/) | Flags loggers writing full payloads with no PII redaction | Yes |
| [CrossRegionFailoverAudit](CrossRegionFailoverAudit/) | Flags multi-region services with no tested automated failover | Yes |
| [BackgroundJobIdempotencyAudit](BackgroundJobIdempotencyAudit/) | Flags side-effecting jobs with no idempotency key | Yes |
| [TLSCipherSuiteAudit](TLSCipherSuiteAudit/) | Flags TLS servers enabling weak ciphers or old protocols | Yes |
| [GraphQLIntrospectionExposureAudit](GraphQLIntrospectionExposureAudit/) | Flags GraphQL schemas with introspection enabled in production | Yes |
| [CICDArtifactSigningAudit](CICDArtifactSigningAudit/) | Flags CI/CD pipelines publishing unsigned artifacts publicly | Yes |
| [DNSZoneTransferAudit](DNSZoneTransferAudit/) | Flags DNS servers allowing zone transfer from any host | Yes |
| [WebhookRetryIdempotencyAudit](WebhookRetryIdempotencyAudit/) | Flags retry-capable webhooks with no idempotency key check | Yes |
| [SecretRotationScheduleAudit](SecretRotationScheduleAudit/) | Flags secrets rotated less often than their own policy requires | Yes |
| [APISunsetHeaderAudit](APISunsetHeaderAudit/) | Flags deprecated endpoints with no Sunset header | Yes |
| [CloudIAMPrivilegeEscalationAudit](CloudIAMPrivilegeEscalationAudit/) | Flags IAM roles combining pass-role and policy-creation permissions | Yes |
| [MessageQueueDeadLetterAudit](MessageQueueDeadLetterAudit/) | Flags message queues with no dead-letter queue configured | Yes |
| [TLSCertificatePinningAudit](TLSCertificatePinningAudit/) | Flags sensitive mobile apps with no TLS certificate pinning | Yes |
| [DataRetentionPolicyAudit](DataRetentionPolicyAudit/) | Flags PII datasets with no defined retention policy | Yes |
| [ServerlessColdStartTimeoutAudit](ServerlessColdStartTimeoutAudit/) | Flags functions whose cold start eats most of the timeout budget | Yes |
| [ContainerEntrypointPrivilegeAudit](ContainerEntrypointPrivilegeAudit/) | Flags container entrypoints running as root | Yes |
| [OAuthRedirectURIValidationAudit](OAuthRedirectURIValidationAudit/) | Flags OAuth clients with wildcard or missing redirect URI checks | Yes |
| [RateLimitBypassHeaderAudit](RateLimitBypassHeaderAudit/) | Flags gateways trusting client-supplied rate-limit headers | Yes |
| [DatabaseCompositeIndexRedundancyAudit](DatabaseCompositeIndexRedundancyAudit/) | Flags composite indexes made redundant by a longer index | Yes |
| [LogInjectionAudit](LogInjectionAudit/) | Flags loggers writing raw unsanitized request bodies | Yes |
| [CSRFTokenReuseAudit](CSRFTokenReuseAudit/) | Flags endpoints with missing or session-unbound CSRF tokens | Yes |
| [KubernetesPodSecurityContextAudit](KubernetesPodSecurityContextAudit/) | Flags pods allowing privilege escalation or running as root | Yes |
| [CloudStorageLifecycleRuleAudit](CloudStorageLifecycleRuleAudit/) | Flags log-storing buckets with no lifecycle rule | Yes |
| [APIPaginationLimitAudit](APIPaginationLimitAudit/) | Flags list endpoints with no or overly large max page size | Yes |
| [APIKeyScopeOverprivilegeAudit](APIKeyScopeOverprivilegeAudit/) | Flags API keys granted scopes beyond the minimum required | Yes |
| [CloudFunctionEnvVarSecretAudit](CloudFunctionEnvVarSecretAudit/) | Flags functions storing credential-shaped values in plaintext env vars | Yes |
| [ServiceMeshMTLSEnforcementAudit](ServiceMeshMTLSEnforcementAudit/) | Flags service mesh mTLS policies set to permissive or disabled | Yes |
| [DatabaseDeadlockRetryStormAudit](DatabaseDeadlockRetryStormAudit/) | Flags deadlock retries configured with no backoff | Yes |
| [WebAppOpenRedirectAudit](WebAppOpenRedirectAudit/) | Flags redirect endpoints with no target URL validation | Yes |
| [APIBulkDeleteConfirmationAudit](APIBulkDeleteConfirmationAudit/) | Flags bulk-delete endpoints with no confirmation token | Yes |
| [ContainerSecretsMountAudit](ContainerSecretsMountAudit/) | Flags containers injecting secrets as env vars instead of files | Yes |
| [DNSWildcardRecordAudit](DNSWildcardRecordAudit/) | Flags wildcard DNS records with an unverified target | Yes |
| [LoadBalancerSSLTerminationAudit](LoadBalancerSSLTerminationAudit/) | Flags load balancers forwarding unencrypted backend traffic | Yes |
| [EventSourcingSnapshotDriftAudit](EventSourcingSnapshotDriftAudit/) | Flags event-sourced snapshots that predate the current schema | Yes |
| [FeatureFlagDependencyCycleAudit](FeatureFlagDependencyCycleAudit/) | Flags feature flag dependency graphs containing a cycle | Yes |
| [GitLFSQuotaAudit](GitLFSQuotaAudit/) | Flags Git LFS usage approaching its storage quota | Yes |
| [KubernetesResourceLimitAudit](KubernetesResourceLimitAudit/) | Flags containers with no CPU or memory limit set | Yes |
| [MobileAppRootDetectionBypassAudit](MobileAppRootDetectionBypassAudit/) | Flags missing or trivially bypassable root/jailbreak detection | Yes |
| [OAuthScopeCreepAudit](OAuthScopeCreepAudit/) | Flags OAuth clients requesting scopes they never use | Yes |
| [QueueMessageVisibilityTimeoutAudit](QueueMessageVisibilityTimeoutAudit/) | Flags visibility timeouts shorter than actual processing time | Yes |
| [SearchIndexFieldLeakageAudit](SearchIndexFieldLeakageAudit/) | Flags PII fields included among indexed/searchable fields | Yes |
| [StorageBucketPublicACLAudit](StorageBucketPublicACLAudit/) | Flags storage buckets with a public-read ACL | Yes |
| [APISchemaVersioningAudit](APISchemaVersioningAudit/) | Flags breaking API changes shipped without a version bump | Yes |
| [CloudCDNOriginExposureAudit](CloudCDNOriginExposureAudit/) | Flags CDN origins that remain directly publicly reachable | Yes |
| [DatabaseTransactionIsolationAudit](DatabaseTransactionIsolationAudit/) | Flags transactions needing serializable isolation that run weaker | Yes |
| [ServerlessFunctionConcurrencyLimitAudit](ServerlessFunctionConcurrencyLimitAudit/) | Flags concurrency exceeding a downstream connection limit | Yes |
| [ContainerRegistryVulnerabilityScanAudit](ContainerRegistryVulnerabilityScanAudit/) | Flags registries with no scan-on-push or no deploy blocking | Yes |
| [KubernetesSecretEncryptionAtRestAudit](KubernetesSecretEncryptionAtRestAudit/) | Flags clusters storing Secrets in etcd without encryption at rest | Yes |
| [MessageBrokerACLAudit](MessageBrokerACLAudit/) | Flags brokers whose default ACL allows any client access | Yes |
| [APIHTTPPipeliningDesyncAudit](APIHTTPPipeliningDesyncAudit/) | Flags frontend/backend chunked-parsing mismatches enabling desync | Yes |
| [DNSCAARecordAudit](DNSCAARecordAudit/) | Flags domains with no CAA record restricting issuing CAs | Yes |
| [OAuthClientSecretRotationAudit](OAuthClientSecretRotationAudit/) | Flags OAuth client secrets rotated less often than policy requires | Yes |
| [WebAppCDNScriptIntegrityAudit](WebAppCDNScriptIntegrityAudit/) | Flags third-party scripts loaded with no Subresource Integrity hash | Yes |
| [CloudKMSKeyUsageAudit](CloudKMSKeyUsageAudit/) | Flags KMS keys granting decrypt permission to any principal | Yes |
| [DatabaseBackupEncryptionAudit](DatabaseBackupEncryptionAudit/) | Flags database backups not encrypted at rest | Yes |
| [LoadBalancerStickySessionAudit](LoadBalancerStickySessionAudit/) | Flags sticky sessions with an unencrypted session cookie | Yes |
| [GitBranchProtectionAudit](GitBranchProtectionAudit/) | Flags default branches allowing force push or skipping PR review | Yes |
| [FeatureFlagAuditLogAudit](FeatureFlagAuditLogAudit/) | Flags feature flag systems with no change audit log | Yes |
| [SearchQueryInjectionAudit](SearchQueryInjectionAudit/) | Flags search queries built via raw string concatenation | Yes |
| [MobileAppUniversalLinkValidationAudit](MobileAppUniversalLinkValidationAudit/) | Flags apps not validating the signing team ID on universal links | Yes |
| [ServiceMeshCircuitBreakerAudit](ServiceMeshCircuitBreakerAudit/) | Flags mesh routes with no circuit breaker configured | Yes |
| [CloudSnapshotPublicShareAudit](CloudSnapshotPublicShareAudit/) | Flags disk/database snapshots shared publicly | Yes |
| [APIRequestSizeLimitAudit](APIRequestSizeLimitAudit/) | Flags endpoints enforcing no maximum request body size | Yes |
| [CloudAutoScalingPolicyAudit](CloudAutoScalingPolicyAudit/) | Flags auto scaling groups with no real scaling range | Yes |
| [DatabaseForeignKeyCascadeAudit](DatabaseForeignKeyCascadeAudit/) | Flags CASCADE deletes pointing at financial/audit data | Yes |
| [WebAppContentSecurityPolicyAudit](WebAppContentSecurityPolicyAudit/) | Flags missing CSP headers or ones allowing unsafe-inline | Yes |
| [ServerlessIAMRoleScopeAudit](ServerlessIAMRoleScopeAudit/) | Flags function roles granting access to a wildcard resource | Yes |
| [ContainerImageTagMutabilityAudit](ContainerImageTagMutabilityAudit/) | Flags mutable 'latest' tags in production or no tag immutability | Yes |
| [KubernetesAdmissionControllerAudit](KubernetesAdmissionControllerAudit/) | Flags clusters with no pod security admission control | Yes |
| [MessageQueueFIFOOrderingAudit](MessageQueueFIFOOrderingAudit/) | Flags order-dependent workloads on a non-FIFO queue | Yes |
| [TLSSessionResumptionAudit](TLSSessionResumptionAudit/) | Flags session resumption with no ticket key rotation | Yes |
| [DataMaskingConsistencyAudit](DataMaskingConsistencyAudit/) | Flags non-deterministic masking breaking cross-table joins | Yes |
| [GitCommitSigningAudit](GitCommitSigningAudit/) | Flags repositories that do not require signed commits | Yes |
| [SearchSynonymExpansionAudit](SearchSynonymExpansionAudit/) | Flags synonym lists stale past their review interval | Yes |
| [MobileAppClipboardAccessAudit](MobileAppClipboardAccessAudit/) | Flags sensitive data copied to clipboard with no auto-clear | Yes |
| [OAuthPKCEEnforcementAudit](OAuthPKCEEnforcementAudit/) | Flags public OAuth clients that do not enforce PKCE | Yes |
| [CloudBillingAlertThresholdAudit](CloudBillingAlertThresholdAudit/) | Flags accounts with no budget alert configured | Yes |
| [DatabaseReadReplicaLagThresholdAudit](DatabaseReadReplicaLagThresholdAudit/) | Flags replica lag exceeding the app's acceptable staleness | Yes |
| [APIErrorMessageLeakageAudit](APIErrorMessageLeakageAudit/) | Flags endpoints exposing raw stack traces in error responses | Yes |
| [FeatureFlagRolloutPercentageAudit](FeatureFlagRolloutPercentageAudit/) | Flags partial rollouts with no kill switch | Yes |
| [ServiceMeshRequestTimeoutPropagationAudit](ServiceMeshRequestTimeoutPropagationAudit/) | Flags callee timeouts not shorter than the caller's | Yes |
| [WebAppHSTSPreloadAudit](WebAppHSTSPreloadAudit/) | Flags missing HSTS or max-age shorter than one year | Yes |
| [ContainerHealthCheckLivenessAudit](ContainerHealthCheckLivenessAudit/) | Flags containers with no liveness or readiness probe | Yes |
| [CloudObjectLockRetentionAudit](CloudObjectLockRetentionAudit/) | Flags compliance-record buckets with no object lock | Yes |
| [DNSDanglingRecordAudit](DNSDanglingRecordAudit/) | Flags DNS records pointing at a deprovisioned resource | Yes |
| [LoadBalancerCrossZoneAudit](LoadBalancerCrossZoneAudit/) | Flags multi-zone targets with cross-zone balancing disabled | Yes |
| [SecretsManagerVersionPruningAudit](SecretsManagerVersionPruningAudit/) | Flags secrets retaining far more old versions than configured | Yes |
| [APIWebhookOutboundSSRFAudit](APIWebhookOutboundSSRFAudit/) | Flags outbound webhooks allowing unvalidated internal IP targets | Yes |
| [TokenLeakScout](TokenLeakScout/) | Flags auth tokens passed in the URL query string | Yes |
| [RetryStormGuard](RetryStormGuard/) | Flags client retries with no jittered backoff | Yes |
| [CookieScopeSentry](CookieScopeSentry/) | Flags session cookies scoped to the parent domain | Yes |
| [JWTAlgConfusionWatch](JWTAlgConfusionWatch/) | Flags JWT verifiers vulnerable to algorithm confusion | Yes |
| [CORSWildcardGuard](CORSWildcardGuard/) | Flags CORS policies allowing credentials with a wildcard origin | Yes |
| [PasswordResetTokenWatch](PasswordResetTokenWatch/) | Flags password reset tokens with no or excessive expiry | Yes |
| [SessionTimeoutSentry](SessionTimeoutSentry/) | Flags sessions with no idle timeout configured | Yes |
| [FileUploadTypeGuard](FileUploadTypeGuard/) | Flags upload endpoints with no content-type allowlist | Yes |
| [XXEParserWatch](XXEParserWatch/) | Flags XML parsers with external entity expansion enabled | Yes |
| [DeserializationGuard](DeserializationGuard/) | Flags unsafe deserialization of untrusted input | Yes |
| [PathTraversalScout](PathTraversalScout/) | Flags file paths built from user input with no validation | Yes |
| [RateLimitHeaderLeakWatch](RateLimitHeaderLeakWatch/) | Flags rate-limit headers exposing internal infra identifiers | Yes |
| [AdminEndpointExposureGuard](AdminEndpointExposureGuard/) | Flags public admin routes with no network-level restriction | Yes |
| [BackupRetentionSentry](BackupRetentionSentry/) | Flags backups retained past the legal maximum period | Yes |
| [CrossTenantDataScout](CrossTenantDataScout/) | Flags multi-tenant queries missing a tenant ID filter | Yes |
| [WebhookReplayGuard](WebhookReplayGuard/) | Flags webhook signatures with no timestamp, enabling replay | Yes |
| [GraphQLBatchingAbuseWatch](GraphQLBatchingAbuseWatch/) | Flags GraphQL servers with no query alias limit | Yes |
| [EnvFileExposureScout](EnvFileExposureScout/) | Flags .env files reachable via a dotfile-serving web server | Yes |
| [TypeConfusionGuard](TypeConfusionGuard/) | Flags endpoints with no strict JSON field type validation | Yes |
| [StaticAssetCacheLeakWatch](StaticAssetCacheLeakWatch/) | Flags cacheable personalized responses missing a Vary header | Yes |
| [ServiceTokenScopeSentry](ServiceTokenScopeSentry/) | Flags service tokens with no audience restriction | Yes |
| [RobotJointTorqueLimitAudit](RobotJointTorqueLimitAudit/) | Flags robot joints commanded past their rated max torque | Yes |
| [SLAMLoopClosureDriftAudit](SLAMLoopClosureDriftAudit/) | Flags SLAM pose drift exceeding the acceptable bound | Yes |
| [RobotEmergencyStopAudit](RobotEmergencyStopAudit/) | Flags missing or too-slow hardware e-stop response | Yes |
| [SensorFusionTimestampSyncAudit](SensorFusionTimestampSyncAudit/) | Flags sensor timestamp skew beyond the fusion tolerance | Yes |
| [RobotBatteryThermalAudit](RobotBatteryThermalAudit/) | Flags battery packs running above their safe temperature | Yes |
| [MotionPlannerCollisionMarginAudit](MotionPlannerCollisionMarginAudit/) | Flags planned paths with clearance below the safety margin | Yes |
| [ROSTopicQoSAudit](ROSTopicQoSAudit/) | Flags safety-critical ROS topics using best-effort QoS | Yes |
| [RobotCalibrationDriftAudit](RobotCalibrationDriftAudit/) | Flags sensors uncalibrated past their review interval | Yes |
| [GripperForceLimitAudit](GripperForceLimitAudit/) | Flags gripper force exceeding the safe limit on fragile objects | Yes |
| [RobotFirmwareOTARollbackAudit](RobotFirmwareOTARollbackAudit/) | Flags OTA updates with no automatic rollback on failure | Yes |
| [LidarPointCloudOcclusionAudit](LidarPointCloudOcclusionAudit/) | Flags lidar occlusion exceeding the perception blind-spot budget | Yes |
| [RobotLocalizationConfidenceAudit](RobotLocalizationConfidenceAudit/) | Flags low localization confidence with no corrective action | Yes |
| [ActuatorDutyCycleAudit](ActuatorDutyCycleAudit/) | Flags actuators run above their rated duty cycle | Yes |
| [RobotNetworkLatencyFailsafeAudit](RobotNetworkLatencyFailsafeAudit/) | Flags no failsafe on control-link loss or excess latency | Yes |
| [PathPlannerDynamicObstacleAudit](PathPlannerDynamicObstacleAudit/) | Flags planners that don't replan for dynamic obstacles | Yes |
| [RobotArmWorkspaceLimitAudit](RobotArmWorkspaceLimitAudit/) | Flags arms with no software-enforced joint limit stop | Yes |
| [SwarmRobotCollisionAvoidanceAudit](SwarmRobotCollisionAvoidanceAudit/) | Flags swarms with no inter-robot collision avoidance | Yes |
| [RobotPowerBudgetAudit](RobotPowerBudgetAudit/) | Flags peak power draw exceeding the power supply rating | Yes |
| [TeleoperationLatencyAudit](TeleoperationLatencyAudit/) | Flags unsafe teleop latency with no predictive display | Yes |
| [RobotSoftwareWatchdogAudit](RobotSoftwareWatchdogAudit/) | Flags control software with no watchdog timer | Yes |
| [CloudVPCPeeringExposureAudit](CloudVPCPeeringExposureAudit/) | Flags transitive routing to untrusted peered VPCs | Yes |
| [DatabaseQueryPlanCacheAudit](DatabaseQueryPlanCacheAudit/) | Flags databases with query plan caching disabled | Yes |
| [WebAppClickjackingFrameOptionsAudit](WebAppClickjackingFrameOptionsAudit/) | Flags pages with no frame-busting header or CSP directive | Yes |
| [ServerlessDeadCodeAudit](ServerlessDeadCodeAudit/) | Flags functions with zero invocations in 90 days | Yes |
| [ContainerSidecarResourceAudit](ContainerSidecarResourceAudit/) | Flags sidecar containers with no resource requests set | Yes |
| [KubernetesNamespaceQuotaAudit](KubernetesNamespaceQuotaAudit/) | Flags namespaces with no resource quota configured | Yes |
| [MessageQueueBackpressureAudit](MessageQueueBackpressureAudit/) | Flags producer throughput outpacing consumers with no backpressure | Yes |
| [APIIdempotentRetryCollapseAudit](APIIdempotentRetryCollapseAudit/) | Flags expensive endpoints not collapsing concurrent duplicate requests | Yes |
| [DNSSECValidationAudit](DNSSECValidationAudit/) | Flags resolvers that do not validate DNSSEC signatures | Yes |
| [OAuthImplicitFlowAudit](OAuthImplicitFlowAudit/) | Flags clients still using the deprecated OAuth implicit flow | Yes |
| [WebAppPermissionsPolicyAudit](WebAppPermissionsPolicyAudit/) | Flags sensitive browser API use with no Permissions-Policy header | Yes |
| [CloudSecurityGroupOverlapAudit](CloudSecurityGroupOverlapAudit/) | Flags admin ports open to 0.0.0.0/0 | Yes |
| [DatabaseConnectionStringRotationAudit](DatabaseConnectionStringRotationAudit/) | Flags connection credentials rotated less often than policy requires | Yes |
| [LoadBalancerIdleTimeoutAudit](LoadBalancerIdleTimeoutAudit/) | Flags LB idle timeout not shorter than backend keep-alive | Yes |
| [GitSubmoduleIntegrityAudit](GitSubmoduleIntegrityAudit/) | Flags submodules not pinned to a fixed commit SHA | Yes |
| [FeatureFlagTargetingOverlapAudit](FeatureFlagTargetingOverlapAudit/) | Flags flags with conflicting targeting rules | Yes |
| [SearchIndexShardImbalanceAudit](SearchIndexShardImbalanceAudit/) | Flags search indexes with significantly imbalanced shard sizes | Yes |
| [MobileAppBiometricFallbackAudit](MobileAppBiometricFallbackAudit/) | Flags biometric auth falling back to a weak PIN | Yes |
| [ServiceMeshJWTAudienceAudit](ServiceMeshJWTAudienceAudit/) | Flags JWT validation that skips the audience claim | Yes |
| [CloudResourceTagComplianceAudit](CloudResourceTagComplianceAudit/) | Flags resources missing required organizational tags | Yes |
| [APIAuthenticationBypassHeaderAudit](APIAuthenticationBypassHeaderAudit/) | Flags trusted internal headers not stripped at the public edge | Yes |
| [ContainerImageBaseEOLAudit](ContainerImageBaseEOLAudit/) | Flags images built on a base image past its end-of-life date | Yes |
| [DatabaseIndexUnusedAudit](DatabaseIndexUnusedAudit/) | Flags indexes with zero scans in the last 30 days | Yes |
| [WebAppSubdomainTakeoverLinkAudit](WebAppSubdomainTakeoverLinkAudit/) | Flags pages linking to a deprovisioned, claimable subdomain | Yes |
| [QueueConsumerLagAudit](QueueConsumerLagAudit/) | Flags queue backlogs exceeding the acceptable maximum | Yes |
| [SecretsScanningPreCommitAudit](SecretsScanningPreCommitAudit/) | Flags repositories with no pre-commit secret scanning | Yes |
| [APIBulkExportRateAudit](APIBulkExportRateAudit/) | Flags bulk-export endpoints with no rate limiting | Yes |
| [CloudLoadBalancerWAFCoverageAudit](CloudLoadBalancerWAFCoverageAudit/) | Flags internet-facing load balancers with no WAF attached | Yes |
| [DatabaseShardKeyHotspotAudit](DatabaseShardKeyHotspotAudit/) | Flags shard keys with lower cardinality than the shard count | Yes |
| [ServerlessVPCConnectivityAudit](ServerlessVPCConnectivityAudit/) | Flags functions needing VPC access with no VPC attachment | Yes |
| [ContainerNetworkPolicyDefaultDenyAudit](ContainerNetworkPolicyDefaultDenyAudit/) | Flags namespaces with no default-deny network policy | Yes |
| [KubernetesClusterAutoscalerAudit](KubernetesClusterAutoscalerAudit/) | Flags clusters with no cluster autoscaler enabled | Yes |
| [MessageQueueEncryptionInTransitAudit](MessageQueueEncryptionInTransitAudit/) | Flags queues with no encryption in transit | Yes |
| [APIGatewayCachePoisoningAudit](APIGatewayCachePoisoningAudit/) | Flags cache keys built from an unvalidated Host header | Yes |
| [DNSOverHTTPSEnforcementAudit](DNSOverHTTPSEnforcementAudit/) | Flags networks allowing arbitrary DNS-over-HTTPS resolvers | Yes |
| [OAuthRefreshTokenRotationAudit](OAuthRefreshTokenRotationAudit/) | Flags refresh tokens that are not rotated on use | Yes |
| [WebAppSameSiteCookieAudit](WebAppSameSiteCookieAudit/) | Flags session cookies set with SameSite=None | Yes |
| [CloudLogRetentionGapAudit](CloudLogRetentionGapAudit/) | Flags log retention below the organization's minimum | Yes |
| [DatabaseSchemaMigrationRollbackAudit](DatabaseSchemaMigrationRollbackAudit/) | Flags destructive migrations shipped with no rollback script | Yes |
| [LoadBalancerHealthCheckGracePeriodAudit](LoadBalancerHealthCheckGracePeriodAudit/) | Flags grace periods shorter than app startup time | Yes |
| [GitForcePushProtectionAudit](GitForcePushProtectionAudit/) | Flags shared feature branches that allow force pushes | Yes |
| [FeatureFlagEnvironmentLeakAudit](FeatureFlagEnvironmentLeakAudit/) | Flags non-production flags enabled in production | Yes |
| [SearchQueryTimeoutAudit](SearchQueryTimeoutAudit/) | Flags search services with no per-query timeout | Yes |
| [MobileAppScreenshotProtectionAudit](MobileAppScreenshotProtectionAudit/) | Flags sensitive screens with no screenshot protection | Yes |
| [ServiceMeshmTLSCertExpiryAudit](ServiceMeshmTLSCertExpiryAudit/) | Flags mTLS certs inside their expiry warning window | Yes |
| [APIClientCertificateRevocationAudit](APIClientCertificateRevocationAudit/) | Flags mTLS configs that skip client cert revocation checks | Yes |
| [APIFieldLevelEncryptionAudit](APIFieldLevelEncryptionAudit/) | Flags PII fields with no field-level encryption | Yes |
| [CloudNATGatewayFailoverAudit](CloudNATGatewayFailoverAudit/) | Flags single-AZ NAT gateways with no redundant gateway | Yes |
| [DatabaseAutovacuumThresholdAudit](DatabaseAutovacuumThresholdAudit/) | Flags dead tuple percentage exceeding the autovacuum threshold | Yes |
| [WebAppAutocompletePasswordFieldAudit](WebAppAutocompletePasswordFieldAudit/) | Flags password fields with autocomplete left fully open | Yes |
| [ServerlessProvisionedConcurrencyAudit](ServerlessProvisionedConcurrencyAudit/) | Flags latency-sensitive functions with no provisioned concurrency | Yes |
| [ContainerHostNamespaceAudit](ContainerHostNamespaceAudit/) | Flags containers sharing the host's PID or network namespace | Yes |
| [KubernetesEtcdBackupAudit](KubernetesEtcdBackupAudit/) | Flags clusters with no etcd backup configured | Yes |
| [MessageQueuePartitionSkewAudit](MessageQueuePartitionSkewAudit/) | Flags topics with significantly skewed partition load | Yes |
| [APIVersionSunsetNotificationAudit](APIVersionSunsetNotificationAudit/) | Flags sunset API versions giving clients no advance notice | Yes |
| [DNSTTLMisconfigurationAudit](DNSTTLMisconfigurationAudit/) | Flags TTLs too high for the intended fast failover | Yes |
| [OAuthStateParameterAudit](OAuthStateParameterAudit/) | Flags authorization code flows that skip state validation | Yes |
| [WebAppClientSideRoutingAuthAudit](WebAppClientSideRoutingAuthAudit/) | Flags SPA route auth with no matching API-side enforcement | Yes |
| [CloudCostAnomalyDetectionAudit](CloudCostAnomalyDetectionAudit/) | Flags accounts with no cost anomaly detection configured | Yes |
| [DatabaseIdleInTransactionAudit](DatabaseIdleInTransactionAudit/) | Flags databases with no idle-in-transaction timeout | Yes |
| [LoadBalancerConnectionDrainAudit](LoadBalancerConnectionDrainAudit/) | Flags load balancers with no connection draining enabled | Yes |
| [GitLargeFileHistoryAudit](GitLargeFileHistoryAudit/) | Flags oversized history blobs with no Git LFS in use | Yes |
| [FeatureFlagStickyBucketingAudit](FeatureFlagStickyBucketingAudit/) | Flags percentage rollouts with no sticky bucketing | Yes |
| [SearchQueryResultCountLimitAudit](SearchQueryResultCountLimitAudit/) | Flags search services with no max result count enforced | Yes |
| [MobileAppInsecureRandomAudit](MobileAppInsecureRandomAudit/) | Flags security tokens generated with a non-crypto RNG | Yes |
| [ServiceMeshSidecarInjectionAudit](ServiceMeshSidecarInjectionAudit/) | Flags mesh-managed namespaces with sidecar injection disabled | Yes |
| [CloudKeyPairReuseAudit](CloudKeyPairReuseAudit/) | Flags SSH key pairs shared across multiple environments | Yes |
| [APIHeaderInjectionAudit](APIHeaderInjectionAudit/) | Flags unsanitized user input reflected into response headers | Yes |
| [ContainerImageLayerCacheAudit](ContainerImageLayerCacheAudit/) | Flags Dockerfiles that bust the layer cache on every code change | Yes |
| [DatabaseReplicationTopologyAudit](DatabaseReplicationTopologyAudit/) | Flags HA databases with zero configured replicas | Yes |
| [WebAppLogoutInvalidationAudit](WebAppLogoutInvalidationAudit/) | Flags logout flows that don't invalidate the session server-side | Yes |
| [QueueMessageSizeLimitAudit](QueueMessageSizeLimitAudit/) | Flags queues with no enforced maximum message size | Yes |
| [SecretsEnvironmentVariableInheritanceAudit](SecretsEnvironmentVariableInheritanceAudit/) | Flags child processes inheriting a secret-bearing full environment | Yes |
| [CloudIAMWildcardPermissionAudit](CloudIAMWildcardPermissionAudit/) | Flags IAM policies that grant wildcard actions or resources | Yes |
| [ContainerRootfsWritableAudit](ContainerRootfsWritableAudit/) | Flags containers running with a writable root filesystem | Yes |
| [MobileAppCertificatePinningAudit](MobileAppCertificatePinningAudit/) | Flags mobile network clients with no TLS certificate pinning | Yes |
| [LoadBalancerHealthCheckIntervalAudit](LoadBalancerHealthCheckIntervalAudit/) | Flags health check intervals too slow to detect failed backends | Yes |
| [APIBatchEndpointAuthAudit](APIBatchEndpointAuthAudit/) | Flags batch endpoints skipping per-item authorization checks | Yes |
| [SecretsRotationAudit](SecretsRotationAudit/) | Flags secrets that have exceeded their max rotation age | Yes |
| [APITokenLeakageInLogsAudit](APITokenLeakageInLogsAudit/) | Flags request logging that records raw auth tokens in plaintext | Yes |
| [WebAppClickjackingFrameAudit](WebAppClickjackingFrameAudit/) | Flags responses missing frame-busting headers, enabling clickjacking | Yes |
| [DatabaseForeignKeyMissingIndexAudit](DatabaseForeignKeyMissingIndexAudit/) | Flags foreign key columns with no supporting index | Yes |
| [MessageQueueVisibilityTimeoutAudit](MessageQueueVisibilityTimeoutAudit/) | Flags visibility timeouts shorter than typical processing time | Yes |
| [ServerlessColdStartLatencyAudit](ServerlessColdStartLatencyAudit/) | Flags functions whose cold start latency exceeds threshold | Yes |
| [FeatureFlagStaleFlagAudit](FeatureFlagStaleFlagAudit/) | Flags fully-rolled-out flags past their cleanup grace period | Yes |
| [ServiceMeshRetryStormAudit](ServiceMeshRetryStormAudit/) | Flags retry policies with no budget cap, risking retry storms | Yes |
| [CloudSnapshotRetentionPolicyAudit](CloudSnapshotRetentionPolicyAudit/) | Flags snapshots with no retention policy configured | Yes |
| [DatabaseIndexFragmentationAudit](DatabaseIndexFragmentationAudit/) | Flags indexes whose fragmentation exceeds the rebuild threshold | Yes |
| [CloudCostUntaggedResourceAudit](CloudCostUntaggedResourceAudit/) | Flags resources with no cost allocation tags | Yes |
| [FeatureFlagOrphanedFlagAudit](FeatureFlagOrphanedFlagAudit/) | Flags flags with no references found in the codebase | Yes |
| [SearchQuerySyntaxInjectionAudit](SearchQuerySyntaxInjectionAudit/) | Flags search queries built via unescaped string interpolation | Yes |
| [MobileAppScreenshotRedactionAudit](MobileAppScreenshotRedactionAudit/) | Flags sensitive screens with no screenshot redaction enabled | Yes |
| [QueueConsumerIdempotencyAudit](QueueConsumerIdempotencyAudit/) | Flags consumers with no idempotency check for redelivered messages | Yes |
| [APIGraphQLBatchQueryAbuseAudit](APIGraphQLBatchQueryAbuseAudit/) | Flags GraphQL endpoints allowing unbounded batched operations | Yes |
| [WebAppIframeSandboxAudit](WebAppIframeSandboxAudit/) | Flags iframes embedding untrusted content with no sandbox attribute | Yes |
| [DatabaseConnectionPoolSaturationAudit](DatabaseConnectionPoolSaturationAudit/) | Flags connection pools approaching saturation | Yes |
| [ServerlessReservedConcurrencyAudit](ServerlessReservedConcurrencyAudit/) | Flags critical functions with no reserved concurrency limit | Yes |
| [GitSubmoduleUntrustedURLAudit](GitSubmoduleUntrustedURLAudit/) | Flags git submodules pointing at non-HTTPS remote URLs | Yes |
| [CloudLoadBalancerIdleTimeoutAudit](CloudLoadBalancerIdleTimeoutAudit/) | Flags LB idle timeouts shorter than backend keep-alive | Yes |
| [MobileAppBackgroundDataLeakAudit](MobileAppBackgroundDataLeakAudit/) | Flags sensitive data visible in app-switcher snapshots | Yes |
| [QueueMessageOrderingAudit](QueueMessageOrderingAudit/) | Flags strict-ordering queues configured as non-FIFO | Yes |
| [SecretsHardcodedInCIConfigAudit](SecretsHardcodedInCIConfigAudit/) | Flags CI/CD configs containing hardcoded credentials | Yes |
| [APISoftDeleteBypassAudit](APISoftDeleteBypassAudit/) | Flags endpoints allowing hard-delete to bypass the soft-delete flag | Yes |
| [DatabaseTableBloatAudit](DatabaseTableBloatAudit/) | Flags tables whose dead-row ratio exceeds the bloat threshold | Yes |
| [CloudRouteTablePropagationAudit](CloudRouteTablePropagationAudit/) | Flags route propagation enabled from a non-allowlisted source | Yes |
| [MessageQueuePoisonPillAudit](MessageQueuePoisonPillAudit/) | Flags queues with no max receive count/dead-letter redirect | Yes |
| [ServerlessEnvVarSecretAudit](ServerlessEnvVarSecretAudit/) | Flags functions storing secrets as plaintext env variables | Yes |
| [LoadBalancerTLSVersionAudit](LoadBalancerTLSVersionAudit/) | Flags listeners still permitting deprecated TLS 1.0/1.1 | Yes |
| [FeatureFlagTargetingRuleConflictAudit](FeatureFlagTargetingRuleConflictAudit/) | Flags flags with overlapping, unprioritized targeting rules | Yes |
| [CloudObjectVersioningAudit](CloudObjectVersioningAudit/) | Flags critical-data buckets with object versioning disabled | Yes |
| [DatabaseDeadlockRateAudit](DatabaseDeadlockRateAudit/) | Flags databases whose deadlock rate exceeds the threshold | Yes |
| [OAuthPKCEMissingAudit](OAuthPKCEMissingAudit/) | Flags public OAuth clients that omit PKCE | Yes |
| [CloudCostReservedInstanceCoverageAudit](CloudCostReservedInstanceCoverageAudit/) | Flags accounts with an excessive on-demand spend ratio | Yes |
| [LoadBalancerSSLCertExpiryAudit](LoadBalancerSSLCertExpiryAudit/) | Flags SSL/TLS certificates expiring within the warning window | Yes |
| [GitTagImmutabilityAudit](GitTagImmutabilityAudit/) | Flags repositories with no tag protection rules | Yes |
| [SecretsVaultLeaseExpiryAudit](SecretsVaultLeaseExpiryAudit/) | Flags vault leases past TTL that were never renewed | Yes |
| [WebAppStrictTransportSubdomainAudit](WebAppStrictTransportSubdomainAudit/) | Flags HSTS headers omitting includeSubDomains | Yes |
| [ContainerAppArmorProfileAudit](ContainerAppArmorProfileAudit/) | Flags containers running with AppArmor profile unconfined | Yes |
| [MobileAppPasteboardExpiryAudit](MobileAppPasteboardExpiryAudit/) | Flags sensitive clipboard writes with no expiry set | Yes |
| [GitLFSOrphanedObjectAudit](GitLFSOrphanedObjectAudit/) | Flags LFS objects with no reachable referencing commit | Yes |
| [SearchQueryCircuitBreakerAudit](SearchQueryCircuitBreakerAudit/) | Flags search clients with no circuit breaker configured | Yes |
| [ServiceMeshShadowTrafficAudit](ServiceMeshShadowTrafficAudit/) | Flags unsanitized production traffic mirrored to non-prod | Yes |
| [APIConditionalRequestETagAudit](APIConditionalRequestETagAudit/) | Flags endpoints not validating If-Match ETag on updates | Yes |
| [DNSDNSSECValidationAudit](DNSDNSSECValidationAudit/) | Flags DNSSEC signing enabled without resolver validation enforced | Yes |
| [WebAppReportingAPIEndpointAudit](WebAppReportingAPIEndpointAudit/) | Flags public reporting endpoints with no rate limiting | Yes |
| [KubernetesHPAThrashingAudit](KubernetesHPAThrashingAudit/) | Flags HPAs with no stabilization window, risking scale thrashing | Yes |
| [APIRequestCoalescingAudit](APIRequestCoalescingAudit/) | Flags high-traffic read endpoints with no request coalescing | Yes |
| [WebAppCookiePrefixAudit](WebAppCookiePrefixAudit/) | Flags sensitive cookies omitting the __Secure-/__Host- prefix | Yes |
| [CloudSecurityGroupOverpermissiveAudit](CloudSecurityGroupOverpermissiveAudit/) | Flags sensitive ports open to 0.0.0.0/0 | Yes |
| [ContainerSysctlOverrideAudit](ContainerSysctlOverrideAudit/) | Flags containers overriding non-namespaced kernel sysctls | Yes |
| [KubernetesServiceAccountTokenAutomountAudit](KubernetesServiceAccountTokenAutomountAudit/) | Flags pods automounting SA tokens without calling the API | Yes |
| [MessageQueueBatchAckAudit](MessageQueueBatchAckAudit/) | Flags consumers acking entire batches, dropping failed messages | Yes |
| [DatabaseAutoincrementExhaustionAudit](DatabaseAutoincrementExhaustionAudit/) | Flags auto-increment columns nearing their type's max value | Yes |
| [LoadBalancerXFFTrustAudit](LoadBalancerXFFTrustAudit/) | Flags backends trusting X-Forwarded-For without LB stripping | Yes |
| [GitPreReceiveHookBypassAudit](GitPreReceiveHookBypassAudit/) | Flags pre-receive hooks that admins can bypass | Yes |
| [FeatureFlagPercentageRoundingAudit](FeatureFlagPercentageRoundingAudit/) | Flags targeting rule percentages that don't sum to 100 | Yes |
| [SearchIndexAliasSwapAudit](SearchIndexAliasSwapAudit/) | Flags alias swaps performed without document count validation | Yes |
| [ServerlessFunctionLayerBloatAudit](ServerlessFunctionLayerBloatAudit/) | Flags function layers exceeding the recommended size threshold | Yes |
| [CloudKMSKeyRotationAudit](CloudKMSKeyRotationAudit/) | Flags customer-managed KMS keys with rotation disabled | Yes |
| [APIResponseHeaderLeakAudit](APIResponseHeaderLeakAudit/) | Flags responses leaking internal details via headers | Yes |
| [WebAppLocalStorageTokenAudit](WebAppLocalStorageTokenAudit/) | Flags auth tokens stored in localStorage/sessionStorage | Yes |
| [MobileAppBiometricDowngradeAudit](MobileAppBiometricDowngradeAudit/) | Flags silent biometric-to-weaker-auth fallback with no notice | Yes |
| [DNSSubdomainTakeoverAudit](DNSSubdomainTakeoverAudit/) | Flags CNAMEs pointing at deprovisioned third-party endpoints | Yes |
| [OAuthTokenAudienceValidationAudit](OAuthTokenAudienceValidationAudit/) | Flags resource servers not validating the token aud claim | Yes |
| [CloudCostSpotInterruptionAudit](CloudCostSpotInterruptionAudit/) | Flags spot-instance workloads with no interruption handler | Yes |
| [ServiceMeshJWTIssuerAudit](ServiceMeshJWTIssuerAudit/) | Flags JWTs accepted from issuers off the trusted allowlist | Yes |
| [DatabasePartitionKeySkewAudit](DatabasePartitionKeySkewAudit/) | Flags partitions heavily skewed above the average row count | Yes |
| [APIWebhookSignatureReplayAudit](APIWebhookSignatureReplayAudit/) | Flags webhooks validating signature but not timestamp/nonce | Yes |
| [WebAppFaviconHijackAudit](WebAppFaviconHijackAudit/) | Flags favicons served from a swappable third-party origin | Yes |
| [DatabaseVacuumFreezeAgeAudit](DatabaseVacuumFreezeAgeAudit/) | Flags tables approaching the transaction ID wraparound limit | Yes |
| [CloudVPCPeeringTransitiveAccessAudit](CloudVPCPeeringTransitiveAccessAudit/) | Flags peering configs relying on unsupported transitive routing | Yes |
| [ContainerAddedCapabilityAudit](ContainerAddedCapabilityAudit/) | Flags undocumented added Linux capabilities on containers | Yes |
| [KubernetesAdmissionWebhookFailurePolicyAudit](KubernetesAdmissionWebhookFailurePolicyAudit/) | Flags admission webhooks using failurePolicy: Ignore | Yes |
| [MessageQueueFanoutAmplificationAudit](MessageQueueFanoutAmplificationAudit/) | Flags topics whose subscriber fanout exceeds the recommended max | Yes |
| [ServerlessDeadLetterQueueMissingAudit](ServerlessDeadLetterQueueMissingAudit/) | Flags async functions with no dead-letter queue configured | Yes |
| [MobileAppExportedComponentAudit](MobileAppExportedComponentAudit/) | Flags exported Android components with no required permission | Yes |
| [LoadBalancerTargetDeregistrationDelayAudit](LoadBalancerTargetDeregistrationDelayAudit/) | Flags deregistration delays shorter than client request timeouts | Yes |
| [GitCommitEmailSpoofingAudit](GitCommitEmailSpoofingAudit/) | Flags repos accepting unsigned commits with unverified authors | Yes |
| [FeatureFlagCrossEnvironmentBleedAudit](FeatureFlagCrossEnvironmentBleedAudit/) | Flags shared flags with no environment key scoping | Yes |
| [SearchIndexMappingExplosionAudit](SearchIndexMappingExplosionAudit/) | Flags dynamic mapping with no total fields limit | Yes |
| [ServiceMeshDestinationRuleConflictAudit](ServiceMeshDestinationRuleConflictAudit/) | Flags multiple destination rules targeting the same host | Yes |
| [CloudCostIdleResourceAudit](CloudCostIdleResourceAudit/) | Flags resources idle past the grace period, wasting spend | Yes |
| [APIGRPCDeadlineMissingAudit](APIGRPCDeadlineMissingAudit/) | Flags gRPC calls made with no deadline set | Yes |
| [WebAppUpgradeInsecureRequestsAudit](WebAppUpgradeInsecureRequestsAudit/) | Flags HTTPS pages loading HTTP subresources with no upgrade directive | Yes |
| [DatabaseLockEscalationAudit](DatabaseLockEscalationAudit/) | Flags queries whose row locks risk escalating to a table lock | Yes |
| [DNSMXRecordSPFAlignmentAudit](DNSMXRecordSPFAlignmentAudit/) | Flags MX hosts not covered by the domain's SPF record | Yes |
| [OAuthImplicitFlowDeprecatedAudit](OAuthImplicitFlowDeprecatedAudit/) | Flags clients still using the deprecated implicit grant flow | Yes |
| [CloudCostDataTransferAudit](CloudCostDataTransferAudit/) | Flags cross-region/AZ data transfer cost above the alert threshold | Yes |
| [GitSubmoduleSubmoduleLoopAudit](GitSubmoduleSubmoduleLoopAudit/) | Flags submodule dependency graphs containing a cycle | Yes |
| [SecretsBrokerAccessLoggingAudit](SecretsBrokerAccessLoggingAudit/) | Flags secrets brokers with access audit logging disabled | Yes |
| [APIRequestReplayNonceAudit](APIRequestReplayNonceAudit/) | Flags signed-request endpoints that don't track seen nonces | Yes |
| [WebAppSubdomainCookieScopeAudit](WebAppSubdomainCookieScopeAudit/) | Flags session cookies overscoped to a parent domain | Yes |
| [DatabaseQueryPlannerStatsAgeAudit](DatabaseQueryPlannerStatsAgeAudit/) | Flags tables with stale query planner statistics | Yes |
| [CloudNetworkACLOrderingAudit](CloudNetworkACLOrderingAudit/) | Flags ACLs where a deny rule shadows a later allow rule | Yes |
| [ContainerLivenessProbeMissingAudit](ContainerLivenessProbeMissingAudit/) | Flags containers with no liveness probe configured | Yes |
| [KubernetesClusterRoleBindingWildcardAudit](KubernetesClusterRoleBindingWildcardAudit/) | Flags ClusterRoleBindings granting wildcard perms to broad subjects | Yes |
| [MessageQueueEncryptionAtRestAudit](MessageQueueEncryptionAtRestAudit/) | Flags queues with encryption at rest disabled | Yes |
| [ServerlessVPCConfigLatencyAudit](ServerlessVPCConfigLatencyAudit/) | Flags VPC-attached functions with no warm ENI pool | Yes |
| [MobileAppWebViewJSInterfaceAudit](MobileAppWebViewJSInterfaceAudit/) | Flags WebViews exposing a JS bridge while loading untrusted content | Yes |
| [LoadBalancerMultiAZDistributionAudit](LoadBalancerMultiAZDistributionAudit/) | Flags targets concentrated in a single availability zone | Yes |
| [GitHistoryRewriteForcePushAudit](GitHistoryRewriteForcePushAudit/) | Flags repos permitting force-push to the default branch | Yes |
| [FeatureFlagDefaultValueMismatchAudit](FeatureFlagDefaultValueMismatchAudit/) | Flags client fallback defaults that mismatch the off-state value | Yes |
| [SearchQueryHighlightInjectionAudit](SearchQueryHighlightInjectionAudit/) | Flags search highlighters rendering unescaped matched terms | Yes |
| [ServiceMeshAuthorizationPolicyDefaultDenyAudit](ServiceMeshAuthorizationPolicyDefaultDenyAudit/) | Flags namespaces with no default-deny authorization policy | Yes |
| [CloudBillingAnomalyAlertAudit](CloudBillingAnomalyAlertAudit/) | Flags spend spikes with no billing anomaly alert configured | Yes |
| [APIRequestBodySizeLimitAudit](APIRequestBodySizeLimitAudit/) | Flags endpoints with no maximum request body size enforced | Yes |
| [WebAppWebSocketOriginValidationAudit](WebAppWebSocketOriginValidationAudit/) | Flags WebSocket servers not validating the Origin header | Yes |
| [DatabaseReplicationSlotLagAudit](DatabaseReplicationSlotLagAudit/) | Flags replication slots retaining excessive WAL | Yes |
| [DNSNegativeCachingTTLAudit](DNSNegativeCachingTTLAudit/) | Flags SOA negative caching TTLs set too high | Yes |
| [OAuthRefreshTokenReuseDetectionAudit](OAuthRefreshTokenReuseDetectionAudit/) | Flags rotating refresh tokens with no reuse detection | Yes |
| [CloudCostCommitmentUtilizationAudit](CloudCostCommitmentUtilizationAudit/) | Flags commitments with utilization below the acceptable minimum | Yes |
| [LoadBalancerRequestRoutingLoopAudit](LoadBalancerRequestRoutingLoopAudit/) | Flags routing rules that forward back to their own listener | Yes |
| [GitHookInjectionAudit](GitHookInjectionAudit/) | Flags repos auto-installing tracked hooks with no review | Yes |
| [SecretsDynamicCredentialTTLAudit](SecretsDynamicCredentialTTLAudit/) | Flags dynamic credentials with TTL exceeding the recommended max | Yes |
| [ContainerImageSignatureVerificationAudit](ContainerImageSignatureVerificationAudit/) | Flags clusters not enforcing image signature verification | Yes |
| [KubernetesNetworkPolicyDefaultAllowAudit](KubernetesNetworkPolicyDefaultAllowAudit/) | Flags namespaces with no default-deny NetworkPolicy | Yes |
| [MessageQueueCrossRegionReplicationAudit](MessageQueueCrossRegionReplicationAudit/) | Flags residency-restricted queues with cross-region replication | Yes |
| [ServerlessColdStartConcurrencyBurstAudit](ServerlessColdStartConcurrencyBurstAudit/) | Flags functions whose peak concurrency exceeds the burst limit | Yes |
| [APIEndpointVersionDeprecationNoticeAudit](APIEndpointVersionDeprecationNoticeAudit/) | Flags past-sunset endpoints returning no deprecation header | Yes |
| [WebAppPostMessageOriginAudit](WebAppPostMessageOriginAudit/) | Flags postMessage listeners that don't validate event.origin | Yes |
| [DatabaseColumnTypeMismatchAudit](DatabaseColumnTypeMismatchAudit/) | Flags foreign keys whose type mismatches the referenced column | Yes |
| [CloudCustomerManagedKeyFallbackAudit](CloudCustomerManagedKeyFallbackAudit/) | Flags encryption that silently falls back off a customer-managed key | Yes |
| [ContainerInitContainerRetryBackoffAudit](ContainerInitContainerRetryBackoffAudit/) | Flags init containers with no restart backoff configured | Yes |
| [KubernetesEphemeralVolumeQuotaAudit](KubernetesEphemeralVolumeQuotaAudit/) | Flags pods using ephemeral storage with no limit set | Yes |
| [MessageQueueRedriveLoopAudit](MessageQueueRedriveLoopAudit/) | Flags DLQ redrive policies pointing back at the source queue | Yes |
| [ServerlessAliasTrafficShiftingAudit](ServerlessAliasTrafficShiftingAudit/) | Flags deployments shifting 100% of traffic with no canary period | Yes |
| [MobileAppDeepLinkIntentFilterAudit](MobileAppDeepLinkIntentFilterAudit/) | Flags deep link intent filters omitting autoVerify | Yes |
| [LoadBalancerListenerCertificateChainAudit](LoadBalancerListenerCertificateChainAudit/) | Flags listeners serving a leaf cert with no intermediate chain | Yes |
| [GitWorktreeStaleLockAudit](GitWorktreeStaleLockAudit/) | Flags index.lock files left behind by a crashed process | Yes |
| [FeatureFlagMultiArmedRolloutAudit](FeatureFlagMultiArmedRolloutAudit/) | Flags multi-variant rollouts with no significance threshold | Yes |
| [SearchQueryBoostManipulationAudit](SearchQueryBoostManipulationAudit/) | Flags unrestricted user-supplied search boost parameters | Yes |
| [ServiceMeshEgressGatewayBypassAudit](ServiceMeshEgressGatewayBypassAudit/) | Flags workloads able to bypass the mesh egress gateway | Yes |
| [CloudResourcePolicyDriftAudit](CloudResourcePolicyDriftAudit/) | Flags resources whose live config has drifted from IaC | Yes |
| [APIGraphQLAliasOverloadAudit](APIGraphQLAliasOverloadAudit/) | Flags GraphQL endpoints allowing unbounded field aliasing | Yes |
| [WebAppServiceWorkerScopeAudit](WebAppServiceWorkerScopeAudit/) | Flags service workers registered with an overbroad scope | Yes |
| [DatabaseConnectionStringPlaintextLogAudit](DatabaseConnectionStringPlaintextLogAudit/) | Flags connection failures logging credentials in plaintext | Yes |
| [DNSAXFRPublicAccessAudit](DNSAXFRPublicAccessAudit/) | Flags DNS servers allowing unauthenticated AXFR zone transfer | Yes |
| [OAuthDeviceCodeFlowPollingAudit](OAuthDeviceCodeFlowPollingAudit/) | Flags device flows not enforcing the issued polling interval | Yes |
| [CloudCostOrphanedVolumeAudit](CloudCostOrphanedVolumeAudit/) | Flags volumes still billed after their instance was terminated | Yes |
| [GitCredentialCacheTimeoutAudit](GitCredentialCacheTimeoutAudit/) | Flags credential cache timeouts exceeding the recommended max | Yes |
| [SecretsTemplateInjectionAudit](SecretsTemplateInjectionAudit/) | Flags user input rendered through the secret-injection template engine | Yes |
| [ContainerDistrolessBaseImageAudit](ContainerDistrolessBaseImageAudit/) | Flags production images with a full shell and package manager | Yes |
| [KafkaConsumerLagThresholdAudit](KafkaConsumerLagThresholdAudit/) | Flags Kafka consumer groups with excessive lag relative to throughput | Yes |
| [S3BucketPublicAclAudit](S3BucketPublicAclAudit/) | Flags S3 buckets with public-read or public-write ACLs | Yes |
| [GraphQLQueryDepthLimitAudit](GraphQLQueryDepthLimitAudit/) | Flags GraphQL servers without query depth limits | Yes |
| [DNSZoneWildcardRecordAudit](DNSZoneWildcardRecordAudit/) | Flags DNS zones with unintentional wildcard records | Yes |
| [TerraformStateUnencryptedBackendAudit](TerraformStateUnencryptedBackendAudit/) | Flags Terraform backends storing state without encryption | Yes |
| [CronJobOverlapScheduleAudit](CronJobOverlapScheduleAudit/) | Flags cron jobs whose duration overlaps the next scheduled run | Yes |
| [RedisEvictionPolicyMismatchAudit](RedisEvictionPolicyMismatchAudit/) | Flags Redis eviction policies mismatched with workload type | Yes |
| [APIGatewayRateLimitBypassAudit](APIGatewayRateLimitBypassAudit/) | Flags API gateway routes where rate limiting can be bypassed | Yes |
| [WebhookHmacVerificationGapAudit](WebhookHmacVerificationGapAudit/) | Flags webhook receivers that skip sender signature verification | Yes |
| [LoadBalancerHealthCheckFlapAudit](LoadBalancerHealthCheckFlapAudit/) | Flags health checks too sensitive, causing backend flapping | Yes |
| [ContainerReadOnlyRootFsAudit](ContainerReadOnlyRootFsAudit/) | Flags containers with an unnecessarily writable root filesystem | Yes |
| [ElasticsearchShardAllocationAudit](ElasticsearchShardAllocationAudit/) | Flags indices with shard counts poorly suited to node count | Yes |
| [OAuthRedirectUriWildcardAudit](OAuthRedirectUriWildcardAudit/) | Flags OAuth clients with wildcard or insecure redirect URIs | Yes |
| [QueueMissingDeadLetterPathAudit](QueueMissingDeadLetterPathAudit/) | Flags message queues without a configured dead-letter queue | Yes |
| [CertificatePinningStalenessAudit](CertificatePinningStalenessAudit/) | Flags certificate pins nearing expiry without a rotation plan | Yes |
| [VirtualMachineSnapshotSprawlAudit](VirtualMachineSnapshotSprawlAudit/) | Flags VMs accumulating old snapshots that bloat storage | Yes |
| [FeatureFlagDormantStateAudit](FeatureFlagDormantStateAudit/) | Flags feature flags stuck at a static rollout state for too long | Yes |
| [DatabaseReplicaStalenessAudit](DatabaseReplicaStalenessAudit/) | Flags read replicas whose replication lag exceeds limits | Yes |
| [IAMRoleTrustPolicyWildcardAudit](IAMRoleTrustPolicyWildcardAudit/) | Flags IAM role trust policies allowing wildcard principals | Yes |
| [CDNCacheKeyQueryStringAudit](CDNCacheKeyQueryStringAudit/) | Flags CDN cache keys that ignore query strings that vary responses | Yes |
| [BackupKeyRotationOverdueAudit](BackupKeyRotationOverdueAudit/) | Flags backup encryption keys overdue for rotation | Yes |
| [ServiceMeshMTLSStrictModeAudit](ServiceMeshMTLSStrictModeAudit/) | Flags service mesh namespaces running permissive instead of strict mTLS | Yes |
| [LogStoreRetentionShortfallAudit](LogStoreRetentionShortfallAudit/) | Flags log retention periods that fall short of compliance requirements | Yes |
| [CORSWildcardCredentialsAudit](CORSWildcardCredentialsAudit/) | Flags CORS configs combining wildcard origin with credentials | Yes |
| [GRPCDeadlinePropagationAudit](GRPCDeadlinePropagationAudit/) | Flags gRPC services that don't propagate deadlines downstream | Yes |
| [KubernetesVoluntaryDrainExposureAudit](KubernetesVoluntaryDrainExposureAudit/) | Flags deployments without a PodDisruptionBudget | Yes |
| [JWTAlgorithmConfusionAudit](JWTAlgorithmConfusionAudit/) | Flags JWT verification accepting 'none' or header-selected algorithms | Yes |
| [AutoscalerCooldownThrashAudit](AutoscalerCooldownThrashAudit/) | Flags autoscaler cooldowns too short, causing thrashing | Yes |
| [SQSVisibilityTimeoutMismatchAudit](SQSVisibilityTimeoutMismatchAudit/) | Flags SQS visibility timeouts shorter than processing time | Yes |
| [StaticSiteCSPReportOnlyAudit](StaticSiteCSPReportOnlyAudit/) | Flags CSP left in report-only mode indefinitely | Yes |
| [DockerComposeExposedDebugPortAudit](DockerComposeExposedDebugPortAudit/) | Flags debug/profiler ports exposed outside development | Yes |
| [VPNSplitTunnelDataExfilAudit](VPNSplitTunnelDataExfilAudit/) | Flags split tunneling enabled for sensitive-data endpoints | Yes |
| [GitLFSMissingTrackingAudit](GitLFSMissingTrackingAudit/) | Flags large binary files not tracked via Git LFS | Yes |
| [PostgresLongRunningTransactionAudit](PostgresLongRunningTransactionAudit/) | Flags transactions open too long, blocking autovacuum | Yes |
| [HelmChartDefaultCredentialsAudit](HelmChartDefaultCredentialsAudit/) | Flags Helm charts shipping hardcoded default credentials | Yes |
| [SessionFixationTokenReuseAudit](SessionFixationTokenReuseAudit/) | Flags auth flows that don't rotate session tokens on login | Yes |
| [EnvoyCircuitBreakerThresholdAudit](EnvoyCircuitBreakerThresholdAudit/) | Flags Envoy clusters without circuit breaker thresholds | Yes |
| [AndroidManifestExportedComponentAudit](AndroidManifestExportedComponentAudit/) | Flags exported Android components with no intent filter or permission | Yes |
| [NginxProxyBufferingSecretLeakAudit](NginxProxyBufferingSecretLeakAudit/) | Flags nginx configs logging upstream auth headers | Yes |
| [CloudFunctionColdStartTimeoutAudit](CloudFunctionColdStartTimeoutAudit/) | Flags function timeouts too close to observed cold-start latency | Yes |
| [ArtifactRegistryUnsignedImageAudit](ArtifactRegistryUnsignedImageAudit/) | Flags unsigned container images deployed to production | Yes |
| [GitBranchProtectionBypassAudit](GitBranchProtectionBypassAudit/) | Flags branch protection allowing force pushes or admin bypass | Yes |
| [RabbitMQQueueMirroringAudit](RabbitMQQueueMirroringAudit/) | Flags unmirrored classic queues in a clustered deployment | Yes |
| [PythonPickleDeserializationAudit](PythonPickleDeserializationAudit/) | Flags pickle.loads used on untrusted or network input | Yes |
| [AzureStorageSASTokenExpiryAudit](AzureStorageSASTokenExpiryAudit/) | Flags SAS tokens with excessive or no expiry | Yes |
| [ChaosExperimentBlastRadiusAudit](ChaosExperimentBlastRadiusAudit/) | Flags chaos experiments with unbounded blast radius or no abort conditions | Yes |
| [GraphDatabaseUnboundedTraversalAudit](GraphDatabaseUnboundedTraversalAudit/) | Flags graph traversals with no depth limit | Yes |
| [CICDArtifactIntegrityAudit](CICDArtifactIntegrityAudit/) | Flags pipelines deploying artifacts without checksum verification | Yes |
| [MultiTenantRowLevelSecurityAudit](MultiTenantRowLevelSecurityAudit/) | Flags multi-tenant tables without row-level security | Yes |
| [EdgeFunctionColdPathSecretAudit](EdgeFunctionColdPathSecretAudit/) | Flags edge functions fetching secrets uncached on every invocation | Yes |
| [ServerlessConcurrencyThrottleAudit](ServerlessConcurrencyThrottleAudit/) | Flags serverless functions without reserved concurrency limits | Yes |

| [GitSubmoduleStalePinAudit](GitSubmoduleStalePinAudit/) | Flags git submodules pinned to a commit far behind the upstream default branch | Yes |

| [DockerHealthcheckMissingIntervalAudit](DockerHealthcheckMissingIntervalAudit/) | Flags Docker container healthchecks configured with an interval too long to catch failures promptly | Yes |

| [TLSCipherSuiteWeakAudit](TLSCipherSuiteWeakAudit/) | Flags TLS listeners offering more weak cipher suites than the configured allowance | Yes |

| [OAuthScopeOverreachAudit](OAuthScopeOverreachAudit/) | Flags OAuth clients granted more scopes than the application declares it needs | Yes |

| [CronJobTimezoneMismatchAudit](CronJobTimezoneMismatchAudit/) | Flags scheduled jobs whose configured timezone offset drifts from the expected execution timezone | Yes |

| [LoadTestThrottleBypassAudit](LoadTestThrottleBypassAudit/) | Flags load test traffic that bypassed rate limiting via a test-only header more than the allowed count | Yes |

| [SecretsManagerVersionPinAudit](SecretsManagerVersionPinAudit/) | Flags application configs pinned to a secrets manager version too far behind the latest rotation | Yes |

| [ServerlessColdStartConcurrencyAudit](ServerlessColdStartConcurrencyAudit/) | Flags serverless functions experiencing more simultaneous cold starts than the configured concurrency ceiling | Yes |

| [CDNOriginFailoverLatencyAudit](CDNOriginFailoverLatencyAudit/) | Flags CDN origin failover events whose latency exceeds the configured maximum | Yes |

| [WebSocketIdleTimeoutAudit](WebSocketIdleTimeoutAudit/) | Flags WebSocket connections left open idle longer than the configured timeout | Yes |

| [GraphQLBatchingAbuseAudit](GraphQLBatchingAbuseAudit/) | Flags GraphQL requests batching more queries per call than the configured abuse threshold | Yes |

| [LogPIIFieldCountAudit](LogPIIFieldCountAudit/) | Flags log entries containing more unredacted PII fields than policy allows | Yes |

| [ContainerImageLayerCountAudit](ContainerImageLayerCountAudit/) | Flags container images with more layers than the recommended maximum, slowing pulls and builds | Yes |

| [HelmReleaseRollbackHistoryAudit](HelmReleaseRollbackHistoryAudit/) | Flags Helm releases retaining fewer stored revisions than required to support a safe rollback | Yes |

| [EnvoyRetryBudgetExhaustionAudit](EnvoyRetryBudgetExhaustionAudit/) | Flags Envoy clusters whose retry budget usage has exceeded the configured ceiling | Yes |

| [RedisClusterSlotMigrationStallAudit](RedisClusterSlotMigrationStallAudit/) | Flags Redis cluster slot migrations that have stalled with more pending slots than expected | Yes |

| [KafkaTopicRetentionMismatchAudit](KafkaTopicRetentionMismatchAudit/) | Flags Kafka topics configured with retention shorter than downstream consumers require | Yes |

| [S3LifecyclePolicyGapAudit](S3LifecyclePolicyGapAudit/) | Flags S3 buckets that have gone without a lifecycle policy review longer than the allowed period | Yes |

| [IAMAccessKeyAgeAudit](IAMAccessKeyAgeAudit/) | Flags IAM access keys older than the organization's maximum rotation age | Yes |

| [VPCFlowLogRetentionAudit](VPCFlowLogRetentionAudit/) | Flags VPC flow logs retained for fewer days than compliance requires | Yes |

| [CertificateAuthorityTrustChainLengthAudit](CertificateAuthorityTrustChainLengthAudit/) | Flags TLS certificate chains longer than the recommended maximum, risking validation issues on constrained clients | Yes |

| [WebhookRetryBackoffCapAudit](WebhookRetryBackoffCapAudit/) | Flags webhook retry backoff configurations whose maximum delay exceeds the configured cap | Yes |

| [APIThrottleHeaderExposureAudit](APIThrottleHeaderExposureAudit/) | Flags API responses exposing more internal throttling headers than the allowed count | Yes |

| [MessageQueuePrefetchOverrunAudit](MessageQueuePrefetchOverrunAudit/) | Flags message queue consumers configured with a prefetch count above the safe processing capacity | Yes |

| [GitRepoSizeThresholdAudit](GitRepoSizeThresholdAudit/) | Flags git repositories whose total size exceeds the recommended threshold for clone performance | Yes |

| [ContainerRestartLoopAudit](ContainerRestartLoopAudit/) | Flags containers restarting more frequently than the threshold indicating a crash loop | Yes |

| [LoadBalancerSSLTerminationLatencyAudit](LoadBalancerSSLTerminationLatencyAudit/) | Flags load balancer SSL termination whose handshake latency exceeds the configured maximum | Yes |

| [DNSTTLStalenessAudit](DNSTTLStalenessAudit/) | Flags DNS records configured with a TTL longer than recommended for records expected to change | Yes |

| [CachePoisoningHeaderCountAudit](CachePoisoningHeaderCountAudit/) | Flags HTTP caches configured to vary on more unkeyed headers than is safe against cache poisoning | Yes |

| [ServiceAccountTokenExpiryAudit](ServiceAccountTokenExpiryAudit/) | Flags service account tokens nearing expiry without a confirmed renewal process | Yes |

| [BackupRestoreTestCoverageAudit](BackupRestoreTestCoverageAudit/) | Flags backup systems that have gone too long since the last successful restore test | Yes |

| [APIDeprecationHeaderMissingAudit](APIDeprecationHeaderMissingAudit/) | Flags deprecated API endpoints missing the deprecation header on more routes than allowed | Yes |

| [KubernetesResourceQuotaBreachAudit](KubernetesResourceQuotaBreachAudit/) | Flags Kubernetes namespaces whose resource quota usage has exceeded the safe operating threshold | Yes |

| [TerraformDriftDetectionAudit](TerraformDriftDetectionAudit/) | Flags Terraform-managed infrastructure with more drifted resources than the acceptable threshold | Yes |

| [LogAggregationPipelineLagAudit](LogAggregationPipelineLagAudit/) | Flags log aggregation pipelines whose ingestion lag exceeds the threshold needed for timely alerting | Yes |

| [GitHookBypassFrequencyAudit](GitHookBypassFrequencyAudit/) | Flags repositories where pre-commit or pre-push hooks were bypassed more than the acceptable count in a week | Yes |

| [ProxyHeaderSpoofingAttemptAudit](ProxyHeaderSpoofingAttemptAudit/) | Flags reverse proxies observing more spoofed forwarding header attempts than the acceptable threshold | Yes |

| [ContainerImageVulnerabilityAgeAudit](ContainerImageVulnerabilityAgeAudit/) | Flags container images carrying a known vulnerability unpatched longer than policy allows | Yes |

| [RateLimitHeaderInconsistencyAudit](RateLimitHeaderInconsistencyAudit/) | Flags API gateways returning rate-limit headers that disagree with actual throttling more than the acceptable count | Yes |

| [SecretRotationLagAudit](SecretRotationLagAudit/) | Flags secrets that have gone unrotated longer than the configured maximum interval | Yes |

| [QueueConsumerStarvationAudit](QueueConsumerStarvationAudit/) | Flags message queue consumer groups with more starved (idle while backlog exists) consumers than acceptable | Yes |

| [LoadShedderThresholdBreachAudit](LoadShedderThresholdBreachAudit/) | Flags load shedding systems dropping a higher percentage of requests than the acceptable threshold | Yes |

| [APIKeyScopeCreepAudit](APIKeyScopeCreepAudit/) | Flags API keys that have accumulated more granted scopes than their original baseline | Yes |

| [EdgeCacheHitRatioDropAudit](EdgeCacheHitRatioDropAudit/) | Flags edge cache deployments whose hit ratio has dropped more than the acceptable threshold | Yes |

| [DistributedLockHoldTimeAudit](DistributedLockHoldTimeAudit/) | Flags distributed locks held longer than the safe maximum, risking contention or deadlock-like stalls | Yes |

| [DatabaseConnectionBorrowTimeoutAudit](DatabaseConnectionBorrowTimeoutAudit/) | Flags connection pool checkouts that wait longer than the acceptable threshold to borrow a connection | Yes |

| [DatabaseBTreeFragmentationAudit](DatabaseBTreeFragmentationAudit/) | Flags B-tree indexes whose fragmentation exceeds the threshold that degrades range scan performance | Yes |

| [APIGatewayVersionSunsetAudit](APIGatewayVersionSunsetAudit/) | Flags API gateway routes approaching sunset with less notice period remaining than policy requires | Yes |

| [FeatureFlagRolloutStallAudit](FeatureFlagRolloutStallAudit/) | Flags feature flag rollouts that have stalled at a partial percentage longer than the acceptable period | Yes |

| [DatabaseConnectionHandleLeakAudit](DatabaseConnectionHandleLeakAudit/) | Flags application processes accumulating more leaked database connection handles than acceptable | Yes |

| [WebhookRetryBackoffMissingAudit](./WebhookRetryBackoffMissingAudit) | Flags outbound webhook delivery configs that retry on failure without any exponential backoff, risking a retry storm against a struggling receiver. |
| [CacheStampedeProtectionMissingAudit](./CacheStampedeProtectionMissingAudit) | Flags cache entries with high read concurrency and no lock or early-refresh protection, risking a stampede on expiry. |
| [ScheduledJobRunDurationOverlapAudit](./ScheduledJobRunDurationOverlapAudit) | Flags scheduled jobs whose typical run duration exceeds their scheduling interval, risking overlapping concurrent runs. |
| [GraphQLNestedQueryDepthGuardAudit](./GraphQLNestedQueryDepthGuardAudit) | Flags GraphQL endpoints that accept deeply nested queries without a depth or complexity limit, a common denial-of-service vector. |
| [SecretRotationOverdueAudit](./SecretRotationOverdueAudit) | Flags stored secrets (API keys, tokens, credentials) that have gone unrotated well past their configured rotation policy. |
| [PaginationCursorLeakAudit](./PaginationCursorLeakAudit) | Flags paginated API endpoints that expose raw internal IDs or offsets as cursors instead of opaque tokens, leaking implementation details. |
| [FeatureFlagOrphanedTargetingAudit](./FeatureFlagOrphanedTargetingAudit) | Flags feature flags whose targeting rules still reference a user segment or cohort that no longer exists. |
| [DatabaseMigrationLockWaitAudit](./DatabaseMigrationLockWaitAudit) | Flags schema migrations that acquire a long-held table lock during peak traffic hours, risking a request pile-up. |
| [APIRateLimitHeaderMissingAudit](./APIRateLimitHeaderMissingAudit) | Flags rate-limited API responses that omit standard rate-limit headers, leaving clients unable to back off intelligently. |
| [BackgroundJobQueueStarvationAudit](./BackgroundJobQueueStarvationAudit) | Flags low-priority background job queues that have gone unprocessed for an extended stretch because higher-priority queues keep winning worker capacity. |
| [TLSCertificateChainIncompleteAudit](./TLSCertificateChainIncompleteAudit) | Flags TLS endpoints serving a leaf certificate without the full intermediate chain, which breaks validation for some clients. |
| [IdempotencyKeyReuseWindowAudit](./IdempotencyKeyReuseWindowAudit) | Flags write APIs whose idempotency-key retention window is shorter than typical client retry windows, allowing accidental duplicate writes. |
| [LogPIIRedactionGapAudit](./LogPIIRedactionGapAudit) | Flags log fields known to carry personally identifiable information that are not passing through a redaction filter before being written. |
| [ContainerBaseImageStalenessAudit](./ContainerBaseImageStalenessAudit) | Flags container images built on a base image that has fallen far behind the latest security-patched release of that base. |
| [EventSchemaBackwardCompatibilityAudit](./EventSchemaBackwardCompatibilityAudit) | Flags event/message schema changes that remove or retype a field still consumed by an active downstream subscriber. |
| [PostLoginSessionTokenReissueGapAudit](./PostLoginSessionTokenReissueGapAudit) | Flags login flows that keep the pre-authentication session token instead of issuing a fresh one on successful login. |
| [BulkExportRateAnomalyAudit](./BulkExportRateAnomalyAudit) | Flags accounts whose data-export volume suddenly spikes far beyond their historical baseline, a common sign of data exfiltration. |
| [DeadCodeFeatureFlagAudit](./DeadCodeFeatureFlagAudit) | Flags feature flags that have been at 100% rollout for a long time but still gate live code, meaning the flag and its dead branch should have been removed. |
| [CORSCredentialedWildcardOriginAudit](./CORSCredentialedWildcardOriginAudit) | Flags CORS configurations that combine a wildcard allowed-origin with credentialed requests, which browsers forbid for good reason but misconfigured proxies sometimes still allow. |
| [DuplicateNotificationSuppressionAudit](./DuplicateNotificationSuppressionAudit) | Flags notification channels that lack deduplication, letting the same event re-trigger repeated alerts to the same user. |
| [APIKeyScopeOverreachAudit](./APIKeyScopeOverreachAudit) | Flags issued API keys whose granted permission scope is far broader than what their actual call history has ever used. |
| [ThumbnailGenerationBombAudit](./ThumbnailGenerationBombAudit) | Flags image-processing pipelines that lack a decompressed-size guard, leaving them exposed to decompression-bomb-style resource exhaustion. |
| [ConfigDriftAcrossEnvironmentsAudit](./ConfigDriftAcrossEnvironmentsAudit) | Flags configuration keys that differ unexpectedly between staging and production without a recorded justification. |
| [OrphanedDNSRecordAudit](./OrphanedDNSRecordAudit) | Flags DNS records still pointing at an endpoint or service that has since been decommissioned, a common setup for subdomain takeover. |
| [BulkDeleteConfirmationGapAudit](./BulkDeleteConfirmationGapAudit) | Flags bulk-delete operations exposed in an admin UI or API that lack a confirmation step or dry-run preview. |
| [TimezoneAmbiguousSchedulingAudit](./TimezoneAmbiguousSchedulingAudit) | Flags scheduled tasks or reminders stored as naive local times without a timezone, which silently shift during daylight-saving transitions. |
| [CheckoutPageScriptIntegrityGapAudit](./CheckoutPageScriptIntegrityGapAudit) | Flags third-party scripts loaded on a page without a subresource integrity hash, letting a compromised CDN inject arbitrary code. |
| [RetryAfterHeaderIgnoredAudit](./RetryAfterHeaderIgnoredAudit) | Flags HTTP clients that keep retrying immediately after a 429/503 response instead of honoring the server's Retry-After header. |
| [SoftDeleteLeakageAudit](./SoftDeleteLeakageAudit) | Flags read queries against soft-deletable tables that forgot to filter out rows already marked deleted, surfacing stale data. |
| [StaleFeatureFlagDefaultMismatchAudit](./StaleFeatureFlagDefaultMismatchAudit) | Flags feature flags whose hardcoded fallback default no longer matches the value the remote flag service has been serving for a long time, so an outage would silently flip behavior. |
| [HardcodedIPAddressAudit](./HardcodedIPAddressAudit) | Flags source code that embeds a literal IP address instead of a configurable hostname, breaking portability and often bypassing TLS hostname verification. |
| [AsyncTaskExceptionSwallowedAudit](./AsyncTaskExceptionSwallowedAudit) | Flags background async tasks whose exceptions are never observed or logged, so failures disappear silently. |
| [DatabaseConnectionStringLoggedAudit](./DatabaseConnectionStringLoggedAudit) | Flags application logs that print a full database connection string, including embedded credentials, during startup or error handling. |
| [RedirectOpenURLAudit](./RedirectOpenURLAudit) | Flags redirect endpoints that accept an arbitrary destination URL from user input without validating it against an allow-list. |
| [BulkEmailUnsubscribeLinkMissingAudit](./BulkEmailUnsubscribeLinkMissingAudit) | Flags bulk/marketing email templates that omit a one-click unsubscribe link, risking spam complaints and compliance violations. |
| [CSRFTokenScopeMismatchAudit](./CSRFTokenScopeMismatchAudit) | Flags state-changing form endpoints whose CSRF token is validated against a scope broader than the single form it was issued for. |
| [WorkerAutoscalerCooldownMissingAudit](./WorkerAutoscalerCooldownMissingAudit) | Flags autoscaling groups with no scale-down cooldown period, which thrash workers up and down under bursty load. |
| [FileUploadExtensionSpoofAudit](./FileUploadExtensionSpoofAudit) | Flags file-upload handlers that trust the client-supplied file extension or MIME type instead of inspecting actual file content. |
| [MetricCardinalityExplosionAudit](./MetricCardinalityExplosionAudit) | Flags metrics whose label set includes a high-cardinality field (like user ID or request ID), which can blow up a time-series database. |
| [SunsetAPIVersionHeaderGapAudit](./SunsetAPIVersionHeaderGapAudit) | Flags API versions marked internally as deprecated that do not send a Deprecation/Sunset header, leaving clients unaware. |
| [ServiceAccountKeyNeverExpiresAudit](./ServiceAccountKeyNeverExpiresAudit) | Flags machine/service-account credentials issued without any expiration date, meaning a leaked key stays valid forever. |
| [ClientSideFeatureGateTrustAudit](./ClientSideFeatureGateTrustAudit) | Flags security- or billing-sensitive feature gates that are enforced only on the client, letting a modified client bypass them entirely. |
| [DatabaseDefaultCredentialAudit](./DatabaseDefaultCredentialAudit) | Flags database instances still running with a vendor-default username/password combination. |
| [PartialOutageSilentDegradationAudit](./PartialOutageSilentDegradationAudit) | Flags services that fall back to cached or default data during a dependency outage without raising any alert, masking real degradation. |
| [WebsocketOriginValidationMissingAudit](./WebsocketOriginValidationMissingAudit) | Flags WebSocket endpoints that accept upgrade requests without validating the Origin header, exposing them to cross-site WebSocket hijacking. |
| [BatchJobPartialFailureMaskingAudit](./BatchJobPartialFailureMaskingAudit) | Flags batch jobs that report overall success even when a subset of individual items failed, masking partial failures from monitoring. |
| [StaleFeatureUsageAnalyticsAudit](./StaleFeatureUsageAnalyticsAudit) | Flags product features still shipped and maintained despite near-zero usage over a sustained measurement window. |
| [JWTAlgorithmPinningGapAudit](./JWTAlgorithmPinningGapAudit) | Flags JWT verification code that accepts the algorithm named in the token header instead of pinning an expected algorithm, enabling alg-confusion attacks (e.g. RS256 downgraded to HS256). |
| [DatabaseSeedScriptSecretAudit](./DatabaseSeedScriptSecretAudit) | Flags database seed/fixture scripts that insert real-looking credentials or API keys instead of clearly fake placeholder values. |
| [LongPollingConnectionLeakAudit](./LongPollingConnectionLeakAudit) | Flags long-polling HTTP connections that never get an enforced server-side timeout, letting abandoned clients hold connections open indefinitely. |
| [AdminPanelDefaultPathAudit](./AdminPanelDefaultPathAudit) | Flags admin or debug panels still reachable at a well-known default path with no additional access restriction. |
| [RaceConditionDoubleSpendAudit](./RaceConditionDoubleSpendAudit) | Flags balance-deduction code paths that read-then-write a balance without a row lock or atomic decrement, enabling a double-spend race. |
| [StaleCacheInvalidationFanoutAudit](./StaleCacheInvalidationFanoutAudit) | Flags cache invalidation logic that only clears a single key when the underlying change actually affects several derived cache keys, leaving the rest stale. |
| [GitHistorySecretLeakAudit](./GitHistorySecretLeakAudit) | Flags git repositories where a secret found in the current codebase still exists in an earlier commit even after being 'removed' in a later one, meaning history rewrite or rotation is required. |
| [MobileAppCertificatePinningMissingAudit](./MobileAppCertificatePinningMissingAudit) | Flags mobile app network clients that skip TLS certificate pinning for endpoints carrying authentication tokens or payment data. |
| [DistributedTraceContextDropAudit](./DistributedTraceContextDropAudit) | Flags service boundaries that fail to propagate the distributed trace context header, breaking end-to-end tracing for that hop. |
| [ExportedDataAnonymizationGapAudit](./ExportedDataAnonymizationGapAudit) | Flags analytics or research data exports that retain directly identifying fields instead of the anonymized/pseudonymized versions the export policy requires. |
| [LoadTestDataPollutionAudit](./LoadTestDataPollutionAudit) | Flags load-testing jobs that write synthetic data into a database without a clear marker, risking pollution of production analytics. |
| [ServerSideRequestForgeryTargetAudit](./ServerSideRequestForgeryTargetAudit) | Flags server-side fetch/webhook-delivery code that resolves a user-supplied URL without blocking internal/metadata-service address ranges, exposing an SSRF path. |
| [ConcurrentFileWriteCorruptionAudit](./ConcurrentFileWriteCorruptionAudit) | Flags file-write code paths lacking atomic write-and-rename semantics, risking a torn/corrupted file if two writers race. |
| [OnCallPagerFatigueAudit](./OnCallPagerFatigueAudit) | Flags on-call rotations whose page volume is so high over a recent window that it risks alert fatigue and missed real incidents. |
| [ArchiveExtractionPathTraversalAudit](./ArchiveExtractionPathTraversalAudit) | Flags archive-extraction code (zip/tar) that writes entries using their raw path without rejecting '../' traversal segments. |
| [ProtoFieldNumberReuseAudit](./ProtoFieldNumberReuseAudit) | Flags Protocol Buffer schema changes that reuse a previously deleted field number, which silently corrupts data for clients on an older schema version. |
| [LoadBalancerHealthCheckFalsePositiveAudit](./LoadBalancerHealthCheckFalsePositiveAudit) | Flags load-balancer health checks that only ping a shallow liveness endpoint instead of a deep check, so a backend with a broken dependency still gets traffic routed to it. |
| [PasswordResetTokenLeakViaReferrerAudit](./PasswordResetTokenLeakViaReferrerAudit) | Flags password-reset pages that embed the reset token in the URL query string while also loading third-party resources, letting the token leak through the Referer header. |
| [BulkAPIResponsePaginationMissingAudit](./BulkAPIResponsePaginationMissingAudit) | Flags list-returning API endpoints with no pagination at all, risking unbounded response sizes as the underlying table grows. |
| [EnvironmentVariableInjectionAudit](./EnvironmentVariableInjectionAudit) | Flags process-spawning code that forwards user-controlled input into a child process's environment variables without sanitization. |
| [MultiTenantRowLevelSecurityGapAudit](./MultiTenantRowLevelSecurityGapAudit) | Flags multi-tenant database tables whose queries rely solely on application-layer tenant filtering with no database-level row security as a backstop. |
| [AsyncIteratorResourceCleanupAudit](./AsyncIteratorResourceCleanupAudit) | Flags async generators/iterators that hold an open resource (file, connection) but never close it if the consumer breaks out early. |
| [SearchIndexFreshnessSLABreachAudit](./SearchIndexFreshnessSLABreachAudit) | Flags search indexes whose last successful reindex is older than the freshness SLA the product promises users. |
| [PushNotificationTokenStaleAudit](./PushNotificationTokenStaleAudit) | Flags device push-notification tokens that have been invalid for a long time but are still targeted by every send, wasting throughput and skewing delivery metrics. |
| [DatabaseReadReplicaStaleReadAudit](./DatabaseReadReplicaStaleReadAudit) | Flags read traffic routed to a replica whose replication lag exceeds the consistency window the calling feature actually requires. |
| [IaCStateBackendEncryptionGapAudit](./IaCStateBackendEncryptionGapAudit) | Flags infrastructure-as-code remote state backends that store state (often containing secrets) without encryption at rest. |
| [ChatbotPromptInjectionBoundaryAudit](./ChatbotPromptInjectionBoundaryAudit) | Flags chatbot system-prompt assembly that concatenates untrusted user or document content directly next to instructions with no delimiter, making prompt injection easier. |
| [ForeignKeyColumnIndexGapAudit](./ForeignKeyColumnIndexGapAudit) | Flags foreign-key columns that have no supporting index, making every join or cascade-delete on them a full table scan. |
| [OutboundEmailSPFAlignmentAudit](./OutboundEmailSPFAlignmentAudit) | Flags sending domains whose SPF record does not include the mail service actually being used to send, which drives deliverability failures and makes spoofing easier to not get flagged. |
| [ContainerUnnecessaryPrivilegeAudit](./ContainerUnnecessaryPrivilegeAudit) | Flags container definitions running in privileged mode or with excessive Linux capabilities when the workload does not need host device access. |
| [BillingUsageMeteringGapAudit](./BillingUsageMeteringGapAudit) | Flags billable API calls that bypass the usage-metering pipeline under certain code paths, causing undercounted customer usage. |
| [StaticSiteCacheBustingMissingAudit](./StaticSiteCacheBustingMissingAudit) | Flags static asset references (JS/CSS bundles) served without a content hash or version query string, causing stale assets to stick around behind a CDN after a deploy. |
| [InternalToolAuthenticationBypassAudit](./InternalToolAuthenticationBypassAudit) | Flags internal admin/ops tools that rely solely on network-location trust (VPN/IP allowlist) with no application-level authentication, so a compromised internal host gets full access. |
| [GracefulShutdownDrainMissingAudit](./GracefulShutdownDrainMissingAudit) | Flags services that terminate on a shutdown signal without draining in-flight requests first, causing dropped connections during every deploy or autoscale-down event. |
| [StaleWebhookEndpointAudit](./StaleWebhookEndpointAudit) | Flags webhook subscriber endpoints that keep failing delivery for a long stretch but are never auto-deactivated, so the publisher keeps paying retry cost for a dead consumer. |
| [ConnectionPoolQueueTimeoutGapAudit](./ConnectionPoolQueueTimeoutGapAudit) | Flags database connection pools that peaked near their configured max with no queue timeout set, risking total request stall instead of graceful backpressure. |
| [OAuthRefreshTokenRotationGapAudit](./OAuthRefreshTokenRotationGapAudit) | Flags OAuth clients whose refresh tokens never rotate on use, so a single leaked long-lived refresh token grants indefinite account access. |
| [KubernetesResourceLimitMissingAudit](./KubernetesResourceLimitMissingAudit) | Flags production Kubernetes workloads deployed without CPU or memory resource limits, risking node-level OOM eviction storms or noisy-neighbor CPU starvation. |
| [LogRetentionComplianceGapAudit](./LogRetentionComplianceGapAudit) | Flags log streams whose configured retention falls short of the compliance-mandated minimum, with audit-log shortfalls treated as high severity. |
| [EmailBounceRateSuppressionGapAudit](./EmailBounceRateSuppressionGapAudit) | Flags email campaigns with a rising hard-bounce rate that are not auto-suppressing those addresses, which drags down sender reputation and deliverability for every subsequent send. |
| [FeatureFlagKillSwitchUntestedAudit](./FeatureFlagKillSwitchUntestedAudit) | Flags feature-flag kill switches that have never actually been flipped off, meaning nobody knows if they would work during a real incident. |
| [StaleBloatedIndexReindexGapAudit](./StaleBloatedIndexReindexGapAudit) | Flags database indexes that have grown heavily bloated with no scheduled reindex, inflating storage and slowing every write that touches them. |
| [ServiceMeshMTLSCoverageGapAudit](./ServiceMeshMTLSCoverageGapAudit) | Flags services with mTLS disabled entirely while handling sensitive data, or left in permissive mode where plaintext traffic is still silently accepted. |
| [BackupRestoreDrillOverdueAudit](./BackupRestoreDrillOverdueAudit) | Flags systems whose last backup-restore drill is older than policy allows, meaning backups exist but nobody has verified they can actually be restored. |
| [APIGatewayTimeoutMismatchAudit](./APIGatewayTimeoutMismatchAudit) | Flags API gateway routes whose timeout is shorter than the upstream service's own timeout, cutting off requests that the upstream would have completed successfully. |
| [CustomerDataExportFormatDriftAudit](./CustomerDataExportFormatDriftAudit) | Flags customer-facing data export jobs that have drifted from their documented schema, either dropping a promised field or silently adding an undocumented one that downstream consumers do not expect. |
| [ScheduledReportDeliverySilentFailureAudit](./ScheduledReportDeliverySilentFailureAudit) | Flags scheduled report runs that get marked successful even though some or all recipients were never actually notified, hiding a delivery outage behind a green status. |
| [ThirdPartyAPIDeprecationUnmonitoredAudit](./ThirdPartyAPIDeprecationUnmonitoredAudit) | Flags third-party API integrations with an announced deprecation date that nobody has entered into a migration backlog, risking a surprise outage on sunset day. |
| [DatabaseReplicationFailoverUntestedAudit](./DatabaseReplicationFailoverUntestedAudit) | Flags production database clusters whose automatic failover has gone untested for a long stretch, or that have no automatic failover configured at all. |
| [UserSessionConcurrencyLimitMissingAudit](./UserSessionConcurrencyLimitMissingAudit) | Flags accounts, especially privileged ones, that have no configured limit on concurrent active sessions, making stolen-credential abuse harder to detect and contain. |
| [CDNCacheKeyParameterLeakAudit](./CDNCacheKeyParameterLeakAudit) | Flags CDN-cached endpoints that return personalized data without including the caller's identity in the cache key, which can serve one user's private response to another. |
| [StorageLifecycleTransitionCostAudit](./StorageLifecycleTransitionCostAudit) | Flags storage buckets with no lifecycle rule even though their objects are old enough that transitioning to cold storage or expiring them would meaningfully cut cost. |
| [TransactionDeadlockRetryJitterGapAudit](./TransactionDeadlockRetryJitterGapAudit) | Flags jobs that retry deadlocked database transactions immediately with no backoff jitter, which under load turns a handful of deadlocks into a self-sustaining retry storm. |
| [GRPCDeadlinePropagationGapAudit](./GRPCDeadlinePropagationGapAudit) | Flags multi-hop gRPC call chains that do not propagate the caller's deadline downstream, so an upstream timeout leaves downstream work running pointlessly. |
| [SearchRelevanceFeedbackLoopGapAudit](./SearchRelevanceFeedbackLoopGapAudit) | Flags search ranking configurations with no click or conversion feedback loop, so ranking quality never improves and a high zero-result rate goes unaddressed. |
| [MobileAppForceUpdateGateMissingAudit](./MobileAppForceUpdateGateMissingAudit) | Flags mobile apps with no enforced minimum version, letting a growing share of users sit on a deprecated backend API that the server team can no longer safely remove. |
| [DataWarehouseColumnPIITaggingGapAudit](./DataWarehouseColumnPIITaggingGapAudit) | Flags warehouse columns that look like PII but carry no sensitivity tag, so column-level masking and access policies silently never apply to them. |
| [CheckoutInventoryOversellRaceAudit](./CheckoutInventoryOversellRaceAudit) | Flags low-stock SKUs whose checkout flow reserves inventory non-atomically, so concurrent checkouts can both succeed and sell more units than actually exist. |
| [APIClientSDKVersionFragmentationAudit](./APIClientSDKVersionFragmentationAudit) | Flags APIs still serving meaningful traffic from ancient client SDK versions, which blocks deprecating old server-side compatibility shims. |
| [IncidentPostmortemActionItemStalenessAudit](./IncidentPostmortemActionItemStalenessAudit) | Flags postmortem action items left open for months, especially ones explicitly meant to prevent the same incident from recurring. |
| [ServerlessColdStartTimeoutRiskAudit](./ServerlessColdStartTimeoutRiskAudit) | Flags serverless functions whose cold-start latency eats up a large share of the caller's timeout budget with no provisioned concurrency to avoid it. |
| [TranslationStringPlaceholderMismatchAudit](./TranslationStringPlaceholderMismatchAudit) | Flags translated strings that dropped a placeholder token present in the source string, which can crash string formatting at runtime for user-facing error messages. |
| [AdminImpersonationAuditLogGapAudit](./AdminImpersonationAuditLogGapAudit) | Flags impersonation sessions where actions were taken but the audit log never recorded which admin was actually behind the wheel, breaking accountability for support-tool abuse. |
| [DatabaseSchemaMigrationRollbackUntestedAudit](./DatabaseSchemaMigrationRollbackUntestedAudit) | Flags production database migrations, especially destructive ones, that were applied without ever testing the rollback path first. |
| [PaymentWebhookReplayProtectionGapAudit](./PaymentWebhookReplayProtectionGapAudit) | Flags payment webhook handlers that trigger actual fund movement but never deduplicate by event ID, so a replayed or retried webhook delivery can double-process a payment. |
| [StaticAnalysisSuppressionCommentDriftAudit](./StaticAnalysisSuppressionCommentDriftAudit) | Flags static-analysis suppression comments that silence a finding with no justification on record, especially ones suppressing a critical-severity rule. |
| [ChaosExperimentBlastRadiusUnboundedAudit](./ChaosExperimentBlastRadiusUnboundedAudit) | Flags production-targeting chaos experiments with no blast-radius limit or automatic abort condition, risking an experiment turning into a real outage. |
| [CustomerSupportMacroStaleInfoAudit](./CustomerSupportMacroStaleInfoAudit) | Flags support canned-response macros that are still in active use but reference deprecated features or outdated pricing, risking agents sending customers wrong information. |
| [CronJobTimezoneDaylightShiftAudit](./CronJobTimezoneDaylightShiftAudit) | Flags cron jobs scheduled in a local timezone that observes daylight saving, so the job silently runs an hour early or late twice a year instead of at a fixed UTC offset. |
| [APIErrorResponseInformationLeakAudit](./APIErrorResponseInformationLeakAudit) | Flags public API endpoints whose error responses leak stack traces or internal hostnames, handing attackers a free reconnaissance map. |
| [DatabaseQueryNPlusOneAudit](./DatabaseQueryNPlusOneAudit) | Flags endpoints whose query count scales with the number of rows returned, the signature of an N+1 query pattern from missing eager loading. |
| [FeatureRolloutPercentageStallAudit](./FeatureRolloutPercentageStallAudit) | Flags gradual feature rollouts that have stalled at a partial percentage for weeks or months, often meaning the ramp was forgotten rather than intentionally paused. |
| [ServiceDependencyCircularCallAudit](./ServiceDependencyCircularCallAudit) | Flags pairs of services that call each other directly, a circular dependency that risks deadlock under load and makes safe independent deploys impossible. |
| [SecretsManagerAccessPolicyWildcardAudit](./SecretsManagerAccessPolicyWildcardAudit) | Flags secrets-manager access policies scoped with a bare wildcard resource pattern, granting access to every secret in the account instead of just the ones a service actually needs. |
| [BulkImportPartialRowFailureSwallowedAudit](./BulkImportPartialRowFailureSwallowedAudit) | Flags bulk import jobs that drop some rows but either mark the whole run successful or never tell the uploading user which rows failed and why. |
| [MultiRegionDeploymentDriftAudit](./MultiRegionDeploymentDriftAudit) | Flags deployment regions whose running version has drifted from the rest of the fleet, especially when the gap has persisted for weeks, risking inconsistent behavior by geography. |
| [WebFormAutofillSensitiveFieldAudit](./WebFormAutofillSensitiveFieldAudit) | Flags sensitive form fields (SSNs, card numbers, one-time codes) that leave browser autocomplete enabled, especially on forms typically filled out on shared or public devices. |
| [GitSubmoduleUnpinnedRefAudit](./GitSubmoduleUnpinnedRefAudit) | Flags git submodules configured to track a branch rather than a pinned commit, so a routine clone or update can silently pull in unreviewed upstream changes. |
| [CustomerChurnRiskSignalIgnoredAudit](./CustomerChurnRiskSignalIgnoredAudit) | Flags accounts showing a sharp usage decline with no active retention play in motion, especially high-value accounts where the churn risk is going unaddressed. |
| [LoadTestEnvironmentProductionParityGapAudit](./LoadTestEnvironmentProductionParityGapAudit) | Flags load tests run on an environment sized well below production, especially when the test data volume also does not match, making the pass/fail result meaningless. |
| [NotificationPreferenceOverrideBypassAudit](./NotificationPreferenceOverrideBypassAudit) | Flags notification campaigns, especially marketing ones, that send through a channel without first checking whether the recipient opted out of it. |
| [APIRequestBodySizeLimitMissingAudit](./APIRequestBodySizeLimitMissingAudit) | Flags upload endpoints with no request body size limit, especially unauthenticated ones, letting anyone exhaust disk or memory with an oversized request. |
| [DataPipelineLateArrivingDataSilentDropAudit](./DataPipelineLateArrivingDataSilentDropAudit) | Flags batch pipelines that silently drop records which arrive after a time window has already closed, which is especially costly when the pipeline feeds billing calculations. |
| [AdminAPIKeyHardcodedInMobileAppAudit](./AdminAPIKeyHardcodedInMobileAppAudit) | Flags mobile apps that embed an admin- or write-scoped API key directly in client code, where any attacker with the APK or IPA can extract and reuse it. |
| [DependencyUpdatePRAutoMergeUngatedAudit](./DependencyUpdatePRAutoMergeUngatedAudit) | Flags repos that auto-merge major dependency version bumps, especially without requiring CI to pass first, letting a breaking upstream release land unreviewed. |
| [CacheInvalidationFanoutMissingDependentKeyAudit](./CacheInvalidationFanoutMissingDependentKeyAudit) | Flags entities with derived cache keys that are not invalidated when the source entity is written, so frequently-updated data keeps serving stale derived values. |
| [LoadBalancerStickySessionImbalanceAudit](./LoadBalancerStickySessionImbalanceAudit) | Flags backends holding a disproportionate share of sticky sessions under a load balancer, meaning one instance quietly absorbs much more traffic than its peers. |
| [APIPaginationInconsistentOrderingAudit](./APIPaginationInconsistentOrderingAudit) | Flags paginated endpoints sorting on a non-unique key, which can cause rows to be duplicated or silently skipped across pages, especially when writes happen mid-paging. |
| [ServiceAccountCrossProjectAccessAudit](./ServiceAccountCrossProjectAccessAudit) | Flags service accounts whose grants reach outside their home project, especially with admin-level access, widening the blast radius if that account's key ever leaks. |
| [WebSocketReconnectStormAudit](./WebSocketReconnectStormAudit) | Flags WebSocket clients that reconnect immediately with no jitter after a disconnect, which turns a brief server restart into a synchronized reconnect storm across the whole fleet. |
| [DatabaseColumnTypeMismatchSilentTruncationAudit](./DatabaseColumnTypeMismatchSilentTruncationAudit) | Flags columns where the application's allowed input length exceeds the database column's capacity, and the database truncates on write instead of raising an error. |
| [ThirdPartyPixelDataSharingConsentGapAudit](./ThirdPartyPixelDataSharingConsentGapAudit) | Flags third-party tracking pixels that fire before the visitor has given consent, especially ones sharing PII in a jurisdiction where that is regulated. |
| [BatchJobConcurrencyLimitExceededAudit](./BatchJobConcurrencyLimitExceededAudit) | Flags batch jobs whose maximum concurrency, multiplied by connections per instance, can exceed a downstream resource's connection limit, risking a self-inflicted outage during a backlog catch-up run. |
| [FeatureFlagOverlappingRuleOrderConflictAudit](./FeatureFlagOverlappingRuleOrderConflictAudit) | Flags feature flags with overlapping targeting rules that disagree on the value to return, so the actual outcome for a user depends on undocumented rule evaluation order. |
| [CustomerSupportTicketAutoCloseResponseGapAudit](./CustomerSupportTicketAutoCloseResponseGapAudit) | Flags support tickets that got auto-closed for inactivity without the customer ever confirming resolution, especially when the customer's own message was the last one left unanswered. |
| [APISchemaOptionalFieldBecameRequiredAudit](./APISchemaOptionalFieldBecameRequiredAudit) | Flags API schema changes that tighten an optional field to required while a measurable share of real clients are still omitting that field, which breaks them on the next request. |
| [DockerImageLayerSecretBakedInAudit](./DockerImageLayerSecretBakedInAudit) | Flags container images with a secret written into an intermediate build layer, which stays extractable from the image history even after a later layer deletes the file, especially dangerous for publicly pushed images. |
| [DataExportEncryptionAtRestGapAudit](./DataExportEncryptionAtRestGapAudit) | Flags scheduled data exports written to intermediate storage without encryption at rest, especially ones containing sensitive data that then sit around for the full retention window. |
| [GraphDatabaseTraversalDepthUnboundedAudit](./GraphDatabaseTraversalDepthUnboundedAudit) | Flags user-triggerable graph traversal queries with no maximum depth bound, especially over graphs that can contain cycles, risking a runaway or effectively infinite traversal. |
| [MobilePushCertificateExpiryAudit](./MobilePushCertificateExpiryAudit) | Flags mobile push notification certificates approaching expiry while still serving active devices, since an expired push cert silently stops all notifications for that platform. |
| [InternalAPIRateLimitBypassViaHeaderAudit](./InternalAPIRateLimitBypassViaHeaderAudit) | Flags API gateways that exempt requests from rate limiting based on a client-supplied header with no server-side verification, letting any caller claim the bypass simply by sending that header. |
| [SearchAutocompletePrivateDataLeakAudit](./SearchAutocompletePrivateDataLeakAudit) | Flags search autocomplete indexes that pull suggestion terms from every user's records without filtering by the requester's own permissions, which can leak the existence of private records to other users. |
| [ScheduledMaintenanceWindowCustomerNotificationGapAudit](./ScheduledMaintenanceWindowCustomerNotificationGapAudit) | Flags maintenance windows that cause downtime but either send no customer notification at all, or send it with less lead time than the committed notice period. |
| [APIKeyRotationBreaksLongRunningJobAudit](./APIKeyRotationBreaksLongRunningJobAudit) | Flags long-running jobs that cache their API credentials once at startup but can run longer than the key rotation interval, risking mid-run authentication failures once the cached key is revoked. |
| [DataAnonymizationReversibleHashAudit](./DataAnonymizationReversibleHashAudit) | Flags fields anonymized with an unsalted hash, which looks anonymized but can be reversed by brute-forcing the input, especially dangerous when the input space (like phone numbers) is small enough to enumerate. |
| [ServiceStartupHealthCheckRaceAudit](./ServiceStartupHealthCheckRaceAudit) | Flags services whose health check passes and starts receiving live traffic before the service has actually confirmed its downstream dependency connections are ready, causing a wave of early errors on every deploy. |
| [RevenueRecognitionDeferredScheduleDriftAudit](./RevenueRecognitionDeferredScheduleDriftAudit) | Flags deferred-revenue recognition schedules whose term no longer matches the actual contract term, especially after a contract amendment, causing revenue to be recognized on the wrong cadence. |
| [APIGatewayCORSWildcardWithCredentialsAudit](./APIGatewayCORSWildcardWithCredentialsAudit) | Flags CORS configurations combining a wildcard or reflected origin with credentialed requests allowed, which either breaks in-browser or silently accepts credentialed requests from any origin. |
| [ScheduledExportJobTimezoneBoundaryAudit](./ScheduledExportJobTimezoneBoundaryAudit) | Flags scheduled exports that compute their day or week boundary in a different timezone than the business actually operates in, which splits a single business day's records across two export files. |
| [InternalDashboardStaleDataSourceAudit](./InternalDashboardStaleDataSourceAudit) | Flags actively-viewed internal dashboards that still read from a deprecated or frozen data source, especially ones people rely on to make decisions, so the numbers on screen quietly stop reflecting reality. |
| [EventSourcingSnapshotStaleReplayCostAudit](./EventSourcingSnapshotStaleReplayCostAudit) | Flags event-sourced aggregates whose snapshot has fallen far behind the target interval, so reconstructing current state means replaying thousands of events on every read. |
| [APIVersionSunsetHeaderIgnoredAudit](./APIVersionSunsetHeaderIgnoredAudit) | Flags API clients that keep calling a deprecated API version well past the published sunset header date, since the integration will break the moment the old version is actually removed. |
| [OnCallRotationTimezoneGapAudit](./OnCallRotationTimezoneGapAudit) | Flags on-call rotation schedules where the configured handoff time falls outside any rotation member's working timezone window, leaving a silent coverage gap during the handoff. |
| [UnindexedCascadeDeleteForeignKeyAudit](./UnindexedCascadeDeleteForeignKeyAudit) | Flags foreign key columns that have no supporting index, which turns every parent-row delete or update cascade check into a full table scan on the child table. |
| [SAMLAssertionReplayWindowAudit](./SAMLAssertionReplayWindowAudit) | Flags SAML single sign-on integrations whose assertion replay window is too wide or whose assertion IDs aren't tracked, letting a captured assertion be replayed to log in again. |
| [CronJobOverlapMutualExclusionGapAudit](./CronJobOverlapMutualExclusionGapAudit) | Flags cron jobs with no mutual-exclusion lock whose typical run duration can exceed their schedule interval, letting two instances of the same job run concurrently and corrupt shared state. |
| [GraphQLQueryComplexityUnboundedAudit](./GraphQLQueryComplexityUnboundedAudit) | Flags GraphQL endpoints with no query complexity or depth limit, letting a single deeply nested or highly repetitive query exhaust server resources. |
| [DataRetentionLegalHoldOverrideGapAudit](./DataRetentionLegalHoldOverrideGapAudit) | Flags records under active legal hold that are still eligible for automatic deletion by the standard retention policy, risking spoliation of evidence. |
| [ServiceConfigDriftAcrossEnvironmentsAudit](./ServiceConfigDriftAcrossEnvironmentsAudit) | Flags configuration values for a service that differ between staging and production in ways not explained by an intentional environment override, a common cause of works-in-staging-breaks-in-prod incidents. |
| [RateLimitHeaderClientBackoffIgnoredAudit](./RateLimitHeaderClientBackoffIgnoredAudit) | Flags internal service clients that keep retrying immediately after receiving a 429 with a Retry-After header instead of honoring it, worsening the exact overload they triggered. |
| [MobileAppDeepLinkOpenRedirectAudit](./MobileAppDeepLinkOpenRedirectAudit) | Flags mobile app deep link handlers that forward a URL parameter to an in-app browser or WebView without validating it against an allowlist, enabling phishing via a trusted-looking link. |
| [DataPipelineSchemaEvolutionBackfillGapAudit](./DataPipelineSchemaEvolutionBackfillGapAudit) | Flags data pipeline schema changes that add a new derived column without backfilling historical records, leaving old rows with null or default values that silently skew aggregate queries. |
| [TLSCertificatePinningStaleBackupPinAudit](./TLSCertificatePinningStaleBackupPinAudit) | Flags mobile apps using certificate pinning whose only backup pin is also approaching expiry, risking a hard outage if the primary cert rotates before a new backup pin ships. |
| [WebhookSigningSecretSharedAcrossTenantsAudit](./WebhookSigningSecretSharedAcrossTenantsAudit) | Flags multi-tenant webhook delivery systems that sign all outgoing webhooks with one shared secret, letting one tenant forge webhook payloads that another tenant's endpoint would accept as authentic. |
| [FeatureFlagStaleDefaultAfterFullRolloutAudit](./FeatureFlagStaleDefaultAfterFullRolloutAudit) | Flags feature flags that reached 100% rollout long ago but whose code default still falls back to the old behavior, so any flag-service outage silently reverts every user to the retired path. |
| [CustomerInvoiceCurrencyRoundingDriftAudit](./CustomerInvoiceCurrencyRoundingDriftAudit) | Flags invoice line items whose per-unit price times quantity, after currency rounding, drifts from the invoice total by more than the currency's smallest unit, causing penny-level reconciliation mismatches at scale. |
| [ServiceMeshRetryBudgetExhaustionAudit](./ServiceMeshRetryBudgetExhaustionAudit) | Flags service mesh retry policies with no retry budget cap, letting a downstream slowdown multiply request volume through automatic retries until the mesh itself causes the outage. |
| [AdminConsoleBulkActionUndoWindowMissingAudit](./AdminConsoleBulkActionUndoWindowMissingAudit) | Flags admin console bulk actions (bulk delete, bulk suspend, bulk role change) that execute immediately with no undo window, turning a single misclick or bad filter into an irreversible mass change. |
| [APIIdempotencyKeyCollisionAcrossUsersAudit](./APIIdempotencyKeyCollisionAcrossUsersAudit) | Flags idempotency key implementations that scope the key globally instead of per-account, letting one user's replayed request accidentally short-circuit and return another user's cached response. |
| [MessageQueueDeadLetterAlertingGapAudit](./MessageQueueDeadLetterAlertingGapAudit) | Flags message queues whose dead-letter queue is actively receiving messages but has no alert configured, so poison messages pile up silently until someone happens to look. |
| [PasswordResetTokenReuseAfterConsumptionAudit](./PasswordResetTokenReuseAfterConsumptionAudit) | Flags password reset flows that fail to invalidate a reset token immediately after it's used, leaving a window where the same token can reset the password a second time. |
| [ContainerLivenessProbeMisdiagnosisRestartLoopAudit](./ContainerLivenessProbeMisdiagnosisRestartLoopAudit) | Flags containers whose liveness probe checks a dependency instead of the process's own health, causing a crash-restart loop whenever that unrelated dependency is briefly unavailable. |
| [CustomerSegmentExportStaleFilterCriteriaAudit](./CustomerSegmentExportStaleFilterCriteriaAudit) | Flags recurring marketing segment exports whose underlying filter criteria haven't been revisited despite the business rule they encode having since changed, silently targeting the wrong audience. |
| [APIBatchEndpointPartialFailureStatusCodeAudit](./APIBatchEndpointPartialFailureStatusCodeAudit) | Flags batch API endpoints that return a blanket 200 OK even when some items in the batch failed, forcing callers to parse the body to discover errors they'd otherwise miss. |
| [InternalToolSharedServiceAccountAttributionGapAudit](./InternalToolSharedServiceAccountAttributionGapAudit) | Flags internal tools that perform privileged actions under one shared service account with no per-user attribution, making it impossible to tell which human actually triggered a given action during an audit. |
| [ScheduledPriceUpdateRaceWithActiveCartAudit](./ScheduledPriceUpdateRaceWithActiveCartAudit) | Flags scheduled price updates that overwrite the active price without reconciling carts already holding the old price, letting a customer check out at a price that no longer exists. |
| [DataWarehouseSlowlyChangingDimensionTypeConfusionAudit](./DataWarehouseSlowlyChangingDimensionTypeConfusionAudit) | Flags warehouse dimension tables implemented as Type 1 (overwrite) when downstream historical reports assume Type 2 (versioned) semantics, silently rewriting history whenever the dimension attribute changes. |
| [BrowserExtensionContentScriptBroadHostPermissionAudit](./BrowserExtensionContentScriptBroadHostPermissionAudit) | Flags browser extensions that request content-script injection on all URLs when their stated functionality only needs a narrow set of domains, an unnecessarily large attack surface and privacy exposure. |
| [TerraformStateLockTimeoutConcurrentApplyAudit](./TerraformStateLockTimeoutConcurrentApplyAudit) | Flags Terraform CI pipelines with a state lock timeout shorter than typical apply duration, causing concurrent runs to fail lock acquisition and potentially bypass locking retries entirely. |
| [CustomerFacingErrorMessageStackTraceLeakAudit](./CustomerFacingErrorMessageStackTraceLeakAudit) | Flags customer-facing error responses that include a raw stack trace or internal exception message, leaking implementation details and sometimes internal file paths or query fragments. |
| [SubscriptionDowngradeFeatureAccessLingersAudit](./SubscriptionDowngradeFeatureAccessLingersAudit) | Flags subscription downgrades where the billing tier changes immediately but access to the previous tier's premium features isn't revoked, letting customers keep paid features for free indefinitely. |
| [InternalChatBotPromptInjectionViaChannelHistoryAudit](./InternalChatBotPromptInjectionViaChannelHistoryAudit) | Flags internal chatbot integrations that feed raw channel message history into an LLM prompt without sanitization, letting any channel member plant an instruction that the bot later follows for someone else. |
| [DatabaseReadReplicaStaleReadAfterWriteAudit](./DatabaseReadReplicaStaleReadAfterWriteAudit) | Flags application flows that write to the primary database and then immediately read from a lagging read replica, risking the user seeing stale or missing data right after their own write. |
| [APIRateLimitQuotaResetBoundaryBurstAudit](./APIRateLimitQuotaResetBoundaryBurstAudit) | Flags API rate limits implemented as a fixed-window counter, letting a client burst up to double its quota by timing requests around the window reset boundary. |
| [EmployeeOffboardingThirdPartySaaSAccessLingersAudit](./EmployeeOffboardingThirdPartySaaSAccessLingersAudit) | Flags offboarded employees whose access to a third-party SaaS tool wasn't revoked because that tool isn't connected to the central identity provider, leaving an active login outside the company's visibility. |
| [MobileAppBackgroundLocationPermissionScopeCreepAudit](./MobileAppBackgroundLocationPermissionScopeCreepAudit) | Flags mobile app features that silently request upgraded background location permission for a capability that only ever needs foreground access, inflating the app's privacy footprint and App Store review risk. |
| [CIArtifactCachePoisoningCrossBranchAudit](./CIArtifactCachePoisoningCrossBranchAudit) | Flags CI build caches keyed in a way that lets a build artifact produced on one branch (including an untrusted fork PR) be reused on a trusted branch's build, enabling a cache-poisoning supply chain attack. |
| [RecommendationModelFeedbackLoopPopularityBiasAudit](./RecommendationModelFeedbackLoopPopularityBiasAudit) | Flags recommendation models retrained on their own click logs without correction for exposure bias, causing already-popular items to compound in visibility while equally relevant items starve for data. |
| [DatabaseMigrationLongRunningLockBlockingWritesAudit](./DatabaseMigrationLongRunningLockBlockingWritesAudit) | Flags schema migrations that take an exclusive table lock for longer than the write-timeout budget of the application, causing a wave of write failures or request timeouts across every caller of that table during deploy. |
| [ScheduledReportRecipientListStaleAfterReorgAudit](./ScheduledReportRecipientListStaleAfterReorgAudit) | Flags scheduled report distribution lists still including recipients who changed roles or left the relevant team after a reorg, leaking internal reports to people who no longer need them. |
| [APIWebhookURLSSRFOnUserSuppliedEndpointAudit](./APIWebhookURLSSRFOnUserSuppliedEndpointAudit) | Flags webhook configuration endpoints that let a user supply an arbitrary callback URL with no validation against internal IP ranges, enabling server-side request forgery against internal services. |
| [CustomerSupportCannedResponseOutdatedPricingAudit](./CustomerSupportCannedResponseOutdatedPricingAudit) | Flags support team canned responses that quote specific pricing or plan details which no longer match the current published pricing page, causing agents to unknowingly misquote customers. |
| [OAuthScopeOverprivilegedConsentPromptAudit](./OAuthScopeOverprivilegedConsentPromptAudit) | Flags OAuth application registrations that request broader scopes than the app's actual feature set uses, inflating the consent prompt and the blast radius of a leaked token. |
| [DatabaseConnectionStringCredentialInCodeHistoryAudit](./DatabaseConnectionStringCredentialInCodeHistoryAudit) | Flags repositories where a database credential was once committed in plaintext and later removed, but remains retrievable from git history, so rotating the credential is the only real fix. |
| [ScheduledJobSilentNoOpWhenInputMissingAudit](./ScheduledJobSilentNoOpWhenInputMissingAudit) | Flags scheduled jobs that exit with a success status when their expected input file or upstream table is missing, instead of failing loudly, so a broken upstream dependency goes unnoticed for cycles. |
| [MultiFactorAuthRecoveryCodeSingleUseViolationAudit](./MultiFactorAuthRecoveryCodeSingleUseViolationAudit) | Flags MFA recovery code implementations that accept a code more than once, turning what should be a single-use backup credential into a reusable bypass if it's ever captured. |
| [ServerlessFunctionEnvironmentVariableSecretPlaintextAudit](./ServerlessFunctionEnvironmentVariableSecretPlaintextAudit) | Flags serverless function configurations that store a secret as a plaintext environment variable instead of a secrets manager reference, exposing it to anyone with console or deployment-log read access. |
| [CustomerNotificationPreferenceDefaultOptInAudit](./CustomerNotificationPreferenceDefaultOptInAudit) | Flags new notification channels shipped with a default opt-in for existing customers who never explicitly consented to that channel, risking a compliance complaint in jurisdictions requiring affirmative consent. |
| [LoadTestDataResidueInProductionDatabaseAudit](./LoadTestDataResidueInProductionDatabaseAudit) | Flags load tests run directly against the production database that leave synthetic test records behind, polluting analytics, search results, and customer-facing lists with fake data. |
| [APIClientPaginationCursorExpiryMidIterationAudit](./APIClientPaginationCursorExpiryMidIterationAudit) | Flags paginated API clients that iterate a large result set using a cursor that can expire mid-iteration, causing a partial dataset to be silently treated as complete once the cursor is rejected. |
| [KubernetesNetworkPolicyDefaultAllowNamespaceAudit](./KubernetesNetworkPolicyDefaultAllowNamespaceAudit) | Flags Kubernetes namespaces with no default-deny NetworkPolicy, letting any pod reach any other pod across the cluster unless someone remembers to add explicit restrictions. |
| [CustomerRefundApprovalThresholdBypassViaSplitAudit](./CustomerRefundApprovalThresholdBypassViaSplitAudit) | Flags refund requests that get split into multiple smaller transactions each falling just under the manager-approval threshold, a pattern consistent with intentional approval bypass. |
| [DataLakeFileFormatSchemaInferenceDriftAudit](./DataLakeFileFormatSchemaInferenceDriftAudit) | Flags data lake tables relying on schema inference from raw files, where a producer's recent change in column order or type silently shifted the inferred schema and broke downstream column assumptions. |
| [WebApplicationFirewallRuleBypassViaEncodingAudit](./WebApplicationFirewallRuleBypassViaEncodingAudit) | Flags WAF rule sets that pattern-match on raw request bodies without first normalizing common encodings (double URL-encoding, Unicode homoglyphs), letting a trivially re-encoded payload slip through undetected. |
| [SubscriptionTrialAbuseSameCardMultipleAccountsAudit](./SubscriptionTrialAbuseSameCardMultipleAccountsAudit) | Flags free-trial signups where the same payment card or device fingerprint is reused across many distinct accounts in a short window, a pattern consistent with trial abuse rather than organic growth. |
| [APIDocumentationExampleUsesRealCustomerDataAudit](./APIDocumentationExampleUsesRealCustomerDataAudit) | Flags published API documentation whose example requests or responses contain what looks like a real customer identifier or data value instead of clearly fake placeholder data, left over from a copy-pasted debugging session. |
| [FeatureFlagDependentFlagOrderingAssumptionAudit](./FeatureFlagDependentFlagOrderingAssumptionAudit) | Flags feature flags whose code assumes a prerequisite flag is already enabled with no runtime check, so enabling the dependent flag alone (without the prerequisite) triggers undefined behavior in production. |
| [DatabaseBackupEncryptionKeyScopeMismatchAudit](./DatabaseBackupEncryptionKeyScopeMismatchAudit) | Flags database backups encrypted with a key whose access policy is broader than the access policy on the live database itself, undermining the point of encrypting the backup in the first place. |
| [ChatSupportTranscriptRetentionExceedsStatedPolicyAudit](./ChatSupportTranscriptRetentionExceedsStatedPolicyAudit) | Flags customer support chat transcripts still stored past the retention period stated in the company's own privacy policy, creating a gap between documented practice and actual practice. |
| [WebhookRetryExponentialBackoffCapMissingAudit](./WebhookRetryExponentialBackoffCapMissingAudit) | Flags webhook delivery retry policies with exponential backoff but no maximum delay cap, letting a long outage push retry intervals out to absurd lengths and effectively abandon delivery once the receiver recovers. |
| [CustomerAccountMergeDuplicateLoyaltyPointsAudit](./CustomerAccountMergeDuplicateLoyaltyPointsAudit) | Flags account merge operations that combine two customer accounts' loyalty point balances without checking for a prior merge or shared referral source, risking double-counted points from an already-reconciled history. |
| [APIRequestSignatureClockSkewToleranceTooWideAudit](./APIRequestSignatureClockSkewToleranceTooWideAudit) | Flags HMAC-signed API request validation that accepts an overly wide timestamp tolerance window, extending the effective lifetime of a captured signed request far beyond what clock drift actually requires. |
| [ScheduledDataExportCompressionBombRiskAudit](./ScheduledDataExportCompressionBombRiskAudit) | Flags scheduled export jobs that decompress user-supplied or third-party archive files without a size or ratio limit, exposing the job to a compression-bomb style resource exhaustion. |
| [InternalServiceDirectoryStaleOwnerContactAudit](./InternalServiceDirectoryStaleOwnerContactAudit) | Flags services registered in the internal service catalog whose listed owning team contact is stale (a disbanded team, a departed on-call alias), leaving nobody to notify when the service breaks. |
| [MobileAppInAppPurchaseReceiptValidationClientSideOnlyAudit](./MobileAppInAppPurchaseReceiptValidationClientSideOnlyAudit) | Flags mobile app in-app purchase flows that validate the purchase receipt only on-device without a server-side verification call, letting a jailbroken or patched client fabricate purchases. |
| [DataPipelineTimezoneNaiveTimestampJoinAudit](./DataPipelineTimezoneNaiveTimestampJoinAudit) | Flags data pipeline joins between tables where one side stores timezone-naive timestamps and the other stores timezone-aware ones, silently misaligning rows by the UTC offset whenever the join key includes time. |
| [AdminPanelExportCSVFormulaInjectionAudit](./AdminPanelExportCSVFormulaInjectionAudit) | Flags admin panel CSV exports that write user-supplied text fields directly into cells without escaping a leading =, +, -, or @, letting a crafted record execute a formula when opened in spreadsheet software. |
| [ServiceLevelObjectiveErrorBudgetBurnAlertMissingAudit](./ServiceLevelObjectiveErrorBudgetBurnAlertMissingAudit) | Flags services with a defined SLO whose error budget is burning fast with no corresponding burn-rate alert configured, so the team only notices after the budget is already exhausted. |
| [CustomerEmailUnsubscribeLinkBrokenForSegmentAudit](./CustomerEmailUnsubscribeLinkBrokenForSegmentAudit) | Flags marketing email templates whose unsubscribe link fails to resolve for a specific customer segment (such as a legacy domain or a merged account), leaving those recipients with no working way to opt out. |
| [DatabaseConnectionPoolLeakOnExceptionPathAudit](./DatabaseConnectionPoolLeakOnExceptionPathAudit) | Flags database access code paths that acquire a connection from the pool but fail to release it on an exception path, slowly leaking the pool dry under sustained error conditions. |
| [APIConsumerPaginationLimitParameterUncappedAudit](./APIConsumerPaginationLimitParameterUncappedAudit) | Flags paginated API endpoints that let the caller set an arbitrarily large page-size parameter with no server-enforced maximum, letting a single request pull the entire dataset and exhaust server memory. |
| [InternalWikiStalePlaybookUnverifiedRunbookAudit](./InternalWikiStalePlaybookUnverifiedRunbookAudit) | Flags incident response runbooks on the internal wiki that haven't been verified against the current system architecture since a major related change, risking an on-call engineer following stale instructions mid-incident. |
| [ThirdPartyOAuthAppOfflineAccessTokenNeverExpiresAudit](./ThirdPartyOAuthAppOfflineAccessTokenNeverExpiresAudit) | Flags third-party integrations granted an OAuth offline-access refresh token that never gets re-validated or expired on the issuing side, so a single stolen token can retain indefinite access even after the integration is uninstalled. |
| [ScheduledBillingRunCurrencyConversionRateStalenessAudit](./ScheduledBillingRunCurrencyConversionRateStalenessAudit) | Flags scheduled billing runs that convert foreign-currency charges using an exchange rate snapshot older than the provider's refresh interval, charging customers at a rate that no longer reflects the market. |
| [ContainerBaseImageUnpinnedTagFloatingAudit](./ContainerBaseImageUnpinnedTagFloatingAudit) | Flags container build definitions that reference a base image by a floating tag like 'latest' or a major-version-only tag, letting an unreviewed upstream update silently change what ships in the next build. |
| [CustomerSupportScreenShareSessionRecordingConsentGapAudit](./CustomerSupportScreenShareSessionRecordingConsentGapAudit) | Flags support team screen-share sessions that get recorded for training or QA purposes without the customer having given explicit consent, risking a privacy complaint and a recording that can't legally be used or retained. |
| [APIGatewayJWTAlgorithmConfusionAcceptedAudit](./APIGatewayJWTAlgorithmConfusionAcceptedAudit) | Flags JWT verification configurations that accept more than one signing algorithm family per key, including both asymmetric and symmetric options, enabling an algorithm-confusion attack where a public key is replayed as an HMAC secret. |
| [ScheduledInventorySyncOversoldThresholdRaceAudit](./ScheduledInventorySyncOversoldThresholdRaceAudit) | Flags inventory sync jobs that reconcile stock counts on a schedule too infrequent relative to checkout velocity, letting concurrent checkouts oversell a limited-stock item between sync cycles. |
| [InternalDocumentationLinkRotToDeprecatedToolAudit](./InternalDocumentationLinkRotToDeprecatedToolAudit) | Flags internal engineering documentation pages still linking to a tool or dashboard that has since been deprecated or retired, sending readers to a dead end during onboarding or an incident. |
| [CustomerTierDowngradeSupportSLABreachAudit](./CustomerTierDowngradeSupportSLABreachAudit) | Flags customer support SLA configurations where a customer's tier was downgraded but their open tickets are still being tracked against the higher tier's response time commitment, risking an SLA breach report on tickets the company no longer owes that level of service for. |
| [DataExportJobMemoryUnboundedRowBufferingAudit](./DataExportJobMemoryUnboundedRowBufferingAudit) | Flags data export jobs that buffer an entire query result set in memory before writing output, instead of streaming row by row, causing an out-of-memory crash once the source table grows past a certain size. |
| [APIErrorRetryClassificationTransientVsPermanentAudit](./APIErrorRetryClassificationTransientVsPermanentAudit) | Flags API clients that apply the same automatic retry logic to both transient errors (like a timeout) and permanent errors (like a 400 validation failure), wasting retry budget on requests that will never succeed. |
| [CustomerAddressValidationBypassAllowsUndeliverableOrderAudit](./CustomerAddressValidationBypassAllowsUndeliverableOrderAudit) | Flags checkout flows that let a customer bypass address validation warnings and still submit an order, leading to a predictable rate of undeliverable shipments and avoidable refund or reshipment costs. |
| [InternalMetricsDashboardPercentileAggregationAcrossHostsAudit](./InternalMetricsDashboardPercentileAggregationAcrossHostsAudit) | Flags monitoring dashboards that average per-host percentile latency values (such as p99) across hosts, a mathematically invalid operation that produces a misleadingly smooth number hiding which specific hosts are actually struggling. |
| [VendorContractAutoRenewalNoticeWindowMissedAudit](./VendorContractAutoRenewalNoticeWindowMissedAudit) | Flags vendor contracts with an auto-renewal clause whose cancellation notice deadline is approaching with no internal review scheduled, risking an unwanted renewal lock-in for another full term. |
| [ServiceAccountKeyNeverRotatedSinceCreationAudit](./ServiceAccountKeyNeverRotatedSinceCreationAudit) | Flags cloud service account keys that have never been rotated since the day they were created, often years ago, representing a long-lived credential whose exposure history can never be fully ruled out. |
| [APIRequestIdempotencyKeyTTLTooShortAudit](./APIRequestIdempotencyKeyTTLTooShortAudit) | Flags API idempotency keys whose server-side TTL expires before the client's own retry window closes, letting a retried request that arrives after expiry be treated as new and double-process a non-idempotent mutation. |
| [CustomerDataExportZipPasswordReusedAudit](./CustomerDataExportZipPasswordReusedAudit) | Flags customer data export archives that are encrypted with the same static password for every export instead of a per-export generated one, especially risky when the archive contains personally identifiable information. |
| [ScheduledJobRetryStormOnSharedDependencyAudit](./ScheduledJobRetryStormOnSharedDependencyAudit) | Flags scheduled jobs that share a downstream dependency with many other jobs and retry on failure with too short a backoff, risking a synchronized retry storm that overwhelms the shared dependency. |
| [DatabaseIndexBloatFromSoftDeletedRowsAudit](./DatabaseIndexBloatFromSoftDeletedRowsAudit) | Flags database tables with a high ratio of soft-deleted rows whose indexes were not built with a partial filter excluding deleted rows, causing indexes to bloat with dead entries that slow every query. |
| [InternalAdminImpersonationSessionNoAuditLogAudit](./InternalAdminImpersonationSessionNoAuditLogAudit) | Flags internal admin tool impersonation sessions that were started without writing an audit log entry, especially when the session grants write access to the impersonated customer's account. |
| [APIClientRetryWithoutJitterThunderingHerdAudit](./APIClientRetryWithoutJitterThunderingHerdAudit) | Flags API client retry implementations that use a fixed retry interval with no random jitter, which synchronizes across a fleet of identically configured clients into a thundering herd against the upstream service. |
| [CustomerSupportMacroLeaksInternalNotesAudit](./CustomerSupportMacroLeaksInternalNotesAudit) | Flags customer support canned-response macros that include an internal-notes placeholder field, risking internal commentary being sent directly to the customer if an agent forgets to remove it before sending. |
| [FeatureFlagKillSwitchNotTestedSinceCreationAudit](./FeatureFlagKillSwitchNotTestedSinceCreationAudit) | Flags feature flag kill switches that have never been toggled off since the flag was created, especially when the flag guards a critical code path, leaving no confidence the kill switch actually works when needed. |
| [DataPipelinePartialWriteOnCrashNoCleanupAudit](./DataPipelinePartialWriteOnCrashNoCleanupAudit) | Flags data pipeline stages that can crash mid-write with no cleanup step to remove partially written rows, especially when the stage writes directly into a shared table read by other consumers. |
| [MobileAppForceUpdateExcludesOfflineUsersAudit](./MobileAppForceUpdateExcludesOfflineUsersAudit) | Flags mobile app force-update logic that requires a live network call to check the minimum supported version, and blocks app launch entirely until that check succeeds, stranding offline users who cannot launch the app at all. |
| [ServiceDependencyCircularHealthCheckDeadlockAudit](./ServiceDependencyCircularHealthCheckDeadlockAudit) | Flags service health checks that call a peer service's health endpoint as part of determining their own health, which deadlocks both services' health checks together if that peer's check depends back on the original service. |
| [CustomerInvoicePDFGenerationTimeoutSilentFailureAudit](./CustomerInvoicePDFGenerationTimeoutSilentFailureAudit) | Flags customer invoice PDF generation jobs that can time out on large invoices without surfacing the failure back to the billing system, leaving the invoice marked as sent when no PDF was ever produced. |
| [APIGatewayRateLimitKeyedOnSpoofableHeaderAudit](./APIGatewayRateLimitKeyedOnSpoofableHeaderAudit) | Flags API gateway rate limit rules that key on a client-supplied header such as a client ID, without the gateway verifying that header against an authenticated identity, letting a caller bypass the limit by rotating the header value. |
| [EmployeeLaptopDiskEncryptionStatusUnverifiedAudit](./EmployeeLaptopDiskEncryptionStatusUnverifiedAudit) | Flags employee laptops whose full-disk encryption status has never been centrally verified by an MDM check-in, especially for devices whose user holds access to customer data, risking unencrypted data exposure if the device is lost. |
| [DataRetentionJobDeletesBeforeBackupCompletesAudit](./DataRetentionJobDeletesBeforeBackupCompletesAudit) | Flags scheduled data retention deletion jobs that purge expired records before the corresponding backup cycle has confirmed completion, risking permanent data loss if the backup that should have captured those records failed silently. |
| [WebhookConsumerMissingReplayNonceCheckAudit](./WebhookConsumerMissingReplayNonceCheckAudit) | Flags webhook consumer endpoints that verify a payload's signature but never check whether its nonce or event ID has already been processed, especially when the payload triggers a financial action that should only ever happen once. |
| [CustomerChurnPredictionModelStaleTrainingDataAudit](./CustomerChurnPredictionModelStaleTrainingDataAudit) | Flags customer churn prediction models whose training data is older than the refresh policy allows, especially when the model's output automatically drives a retention offer, risking offers tuned to outdated customer behavior. |
| [ScheduledReportEmailAttachmentSizeLimitSilentDropAudit](./ScheduledReportEmailAttachmentSizeLimitSilentDropAudit) | Flags scheduled report emails whose attachment can grow past the outbound mail server's size limit, where the mail server silently drops the attachment instead of bouncing, and the failure is never reported back to the recipient or job owner. |
| [APIDeprecationSunsetDateInPastStillServingAudit](./APIDeprecationSunsetDateInPastStillServingAudit) | Flags API endpoints whose published deprecation sunset date has already passed but which are still live and serving traffic, meaning the documented removal timeline no longer matches reality for any caller relying on it. |
| [InternalServiceMeshMTLSOptOutFlagLeftEnabledAudit](./InternalServiceMeshMTLSOptOutFlagLeftEnabledAudit) | Flags services still running with a temporary mTLS opt-out flag enabled in the service mesh, originally meant for a short migration window, especially when the service handles traffic from other teams that assume mesh-wide encryption is enforced. |
| [CustomerAccountDeletionCascadeMissesAuditLogsAudit](./CustomerAccountDeletionCascadeMissesAuditLogsAudit) | Flags customer account deletion jobs whose cascading delete definition excludes the audit log table, so the account's personal data lingers in audit records even after a legally mandated deletion request is marked complete. |
| [DatabaseQueryPlanRegressionAfterStatsStaleAudit](./DatabaseQueryPlanRegressionAfterStatsStaleAudit) | Flags database queries whose underlying table statistics have gone stale past the auto-analyze threshold, risking the query planner picking a regressed plan, especially dangerous for queries that run on a latency-sensitive hot path. |
| [ThirdPartyWidgetScriptIntegrityHashMissingAudit](./ThirdPartyWidgetScriptIntegrityHashMissingAudit) | Flags third-party widget scripts embedded via a script tag with no subresource integrity hash pinned, especially when the widget is loaded on the checkout page, letting a compromised third-party CDN inject arbitrary code into a payment flow. |
| [ScheduledCacheWarmJobRaceWithDeploymentAudit](./ScheduledCacheWarmJobRaceWithDeploymentAudit) | Flags scheduled cache warming jobs that run on a fixed schedule independent of the deployment pipeline, especially when the cache is keyed by build version, risking the job warming entries for a version that a concurrent deploy is about to replace. |
| [ServerlessColdStartTimeoutMaskedAsErrorAudit](./ServerlessColdStartTimeoutMaskedAsErrorAudit) | Flags serverless functions whose cold-start latency can exceed the calling client's request timeout, so a cold invocation is reported to the client as a generic error rather than a slow-start condition, especially when the client blindly retries it as transient. |
| [CustomerLoyaltyPointsExpiryNotCommunicatedAudit](./CustomerLoyaltyPointsExpiryNotCommunicatedAudit) | Flags loyalty program point balances that expire on a fixed schedule without the customer ever receiving an advance notice, leading to point balances silently vanishing and a predictable wave of support complaints. |
| [APIBulkDeleteEndpointNoConfirmationCountAudit](./APIBulkDeleteEndpointNoConfirmationCountAudit) | Flags bulk-delete API endpoints that accept a broad wildcard-style filter without first returning a preview count of how many rows would be affected, risking a client typo silently deleting far more than intended. |
| [ServiceHealthCheckAlwaysReturnsHealthyAudit](./ServiceHealthCheckAlwaysReturnsHealthyAudit) | Flags service health check endpoints that always return healthy regardless of downstream dependency status, especially when the load balancer relies on that endpoint to decide whether to keep routing traffic to the instance. |
| [CustomerReviewModerationQueueStaleBacklogAudit](./CustomerReviewModerationQueueStaleBacklogAudit) | Flags customer review moderation queues whose backlog has aged past the moderation SLA, especially when unreviewed submissions auto-publish after a timeout, letting unmoderated content go live purely because the queue fell behind. |
| [DataWarehouseETLJobOverwritesPartitionMidQueryAudit](./DataWarehouseETLJobOverwritesPartitionMidQueryAudit) | Flags ETL load jobs that overwrite a table partition in place rather than swapping in a new one atomically, especially when there's no query isolation guaranteeing in-flight analytical queries aren't reading a half-overwritten partition. |
| [MobileAppPushTokenNotInvalidatedOnLogoutAudit](./MobileAppPushTokenNotInvalidatedOnLogoutAudit) | Flags mobile app push notification tokens that remain registered against a device after the user logs out, especially when the token stays tied to the previous account's identity, risking notifications meant for one account reaching whoever is logged in next. |
| [APIErrorResponseInconsistentSchemaAcrossEndpointsAudit](./APIErrorResponseInconsistentSchemaAcrossEndpointsAudit) | Flags API surfaces where different endpoints return error responses in incompatible shapes, especially when there's no documented shared error contract, forcing every client integration to special-case error parsing per endpoint. |
| [ScheduledCertificateRenewalNoRollbackPlanAudit](./ScheduledCertificateRenewalNoRollbackPlanAudit) | Flags scheduled TLS certificate renewal jobs that run fully automated with no defined rollback path to the prior certificate, risking an extended outage if the newly issued certificate is misconfigured or rejected by clients. |
| [CustomerSupportTicketAutoCloseIgnoresPendingReplyAudit](./CustomerSupportTicketAutoCloseIgnoresPendingReplyAudit) | Flags customer support ticket auto-close automation that closes tickets purely on a customer inactivity timer, without checking whether the ticket is actually waiting on an agent's reply rather than the customer's, closing tickets the company itself hadn't answered yet. |
| [InternalFeatureFlagTargetingRuleOrderDependentAudit](./InternalFeatureFlagTargetingRuleOrderDependentAudit) | Flags feature flag targeting rule sets whose final outcome depends on the order the rules are evaluated in, when that order can be changed by an editor without any review step calling out the order-dependence, risking a silent behavior change from a reorder that looked cosmetic. |
| [DataExportAPIRespectsRowLimitNotByteLimitAudit](./DataExportAPIRespectsRowLimitNotByteLimitAudit) | Flags data export API endpoints that cap the number of rows returned per page but not the total response byte size, especially when rows can contain large blob or free-text fields, letting a capped-row request still return an unbounded response payload. |
| [ServiceAccountPermissionsGrantedBroaderThanUsedAudit](./ServiceAccountPermissionsGrantedBroaderThanUsedAudit) | Flags service accounts whose granted permission scope is broader than what its observed API call history actually uses, and which has never been reviewed against that usage, leaving an unnecessarily wide blast radius if the credential is ever compromised. |
| [CustomerOnboardingChecklistStepSilentlySkippableAudit](./CustomerOnboardingChecklistStepSilentlySkippableAudit) | Flags customer onboarding checklist steps that the UI allows a user to skip without recording that the skip happened, especially when the step gates a compliance requirement, leaving no trail showing the requirement was ever bypassed. |
| [APIThrottlingAppliesPerInstanceNotGloballyAudit](./APIThrottlingAppliesPerInstanceNotGloballyAudit) | Flags API rate limiting implementations that enforce their limit independently per server instance rather than against a shared global counter, especially when traffic is load-balanced across many instances, letting a caller multiply their effective limit by the instance count. |
| [DataAnonymizationJobLeavesJoinableQuasiIdentifiersAudit](./DataAnonymizationJobLeavesJoinableQuasiIdentifiersAudit) | Flags data anonymization jobs that strip only direct identifiers like name and email while leaving quasi-identifiers such as birth date, zip code, and gender intact, which remain joinable against other datasets to re-identify individuals. |
| [ScheduledDatabaseFailoverTestNeverActuallyFailsOverAudit](./ScheduledDatabaseFailoverTestNeverActuallyFailsOverAudit) | Flags scheduled database failover drills that only validate configuration and connectivity without ever triggering a real failover event, leaving the team with false confidence that failover works when it has never actually been exercised. |
## Getting started

Clone the repository, choose an agent directory, and follow that agent's README.

```bash
git clone https://github.com/ASHTOW2102/AI_AGENTS.git
cd AI_AGENTS
```

Each agent keeps its own dependencies and environment example. Never commit a populated .env file.
