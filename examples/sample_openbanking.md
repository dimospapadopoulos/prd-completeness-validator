# Open Banking Payment Integration - UK Markets

## Executive Summary

**Problem Statement:**
Customers face friction at checkout due to limited payment options and slow bank transfer processing. Customer feedback shows 31% of UK customers would prefer to pay directly from their bank account, but current bank transfer solutions take 3-5 days to clear, causing fulfillment delays and customer complaints.

**Business Case:**
Open Banking enables instant bank-to-bank payments with immediate confirmation, reducing payment processing fees from 1.4% (card) to 0.3% (Open Banking). For our £45M annual UK GMV, this represents £495K in annual savings while improving customer experience.

**Solution:**
Integrate TrueLayer's Open Banking API to enable instant bank payments for UK customers, with real-time payment confirmation and automated reconciliation.

**Value Proposition:**
- Customers: Instant payment confirmation, no card details needed, lower fees
- Business: 75% lower payment costs, reduced fraud risk, faster settlement
- Operations: Automated reconciliation, reduced manual payment processing

## Success Metrics

**Primary KPIs:**
- Target: 20% of UK customers adopt Open Banking within 6 months post-launch
- Goal: Process £9M through Open Banking in Year 1 (20% of UK GMV)
- Metric: Reduce payment processing costs by £450K annually
- Benchmark: Achieve <2% payment failure rate (vs 4% industry average)

**Secondary Metrics:**
- Measure: Customer satisfaction score for checkout experience +15pts
- Target: 95% of Open Banking payments confirm within 60 seconds
- KPI: Reduce payment-related support tickets by 30%

## Assumptions

**Market & User Behavior:**
- Assume 40% of UK customers have used Open Banking before (industry data: 35%)
- Assume bank adoption will be gradual, reaching 20% penetration in 6 months
- User segments will prefer: millennials (35%), cost-conscious buyers (45%)

**Technical:**
- TrueLayer API will maintain 99.5% uptime SLA
- Banks will process payments within 60 seconds 90% of the time
- Our checkout infrastructure can handle 500 concurrent Open Banking sessions

**Business:**
- Legal approval for UK market would launch in Q2 2025
- FCA compliance requirements will be met via TrueLayer's licensing
- Payment reconciliation would be built into existing finance systems

**Rollout:**
- Phase 1 (UK only) would be built and launched Q2 2025
- Phase 2 (EU markets) TBC Q3 2025 pending regulatory review

## Scope & Requirements

### In Scope - Phase 1 (UK Market)

| Capability | Market | Release | Priority |
|------------|--------|---------|----------|
| TrueLayer integration | UK | Phase 1 | High |
| Real-time payment confirmation | UK | Phase 1 | High |
| Automated reconciliation | UK | Phase 1 | High |
| Mobile web support | UK | Phase 1 | High |
| Desktop web support | UK | Phase 1 | High |
| Refunds via Open Banking | UK | Phase 1 | Medium |
| Payment analytics dashboard | UK | Phase 1 | Low |

### Out of Scope - Phase 1

| Requirement | Market | Phase | Priority |
|-------------|--------|-------|----------|
| EU market support (SEPA) | EU | Phase 2 | TBC |
| Recurring payments | UK | Phase 2 | Medium |
| Business account payments | UK | Phase 2 | Low |
| Open Banking for refunds only | UK | Out of immediate scope | Low |

**Localization:**
- UK market compliance with PSRs (Payment Services Regulations)
- Display amounts in GBP only (Phase 1)
- UK bank logos and branding

**Country-Specific:**
- UK: FCA regulated via TrueLayer TPP license
- Region: England, Scotland, Wales, Northern Ireland (full UK coverage)

## User Journeys

### Journey 1: First-time Open Banking User

**As a** UK customer buying tickets for the first time
**I'd like to** pay directly from my bank account without entering card details
**So that** I can complete checkout quickly and securely without sharing card information

**JTBD:** Make a secure payment without card details while getting instant confirmation

**Flow:**
1. Customer selects "Pay with Bank" at checkout
2. Sees list of supported UK banks (visual bank selection)
3. Clicks their bank → Redirects to bank's app/login
4. Authenticates with bank (biometric/passcode)
5. Confirms payment amount
6. Returns to our site with instant confirmation
7. Receives order confirmation email immediately

### Journey 2: Returning Customer (Happy Path)

**As a** returning customer who used Open Banking before
**I'd like to** complete payment in one tap
**So that** checkout is as fast as Apple Pay

**Flow:**
1. Customer sees "Pay with [Bank Name]" (saved preference)
2. One tap → Opens bank app (pre-authenticated)
3. Confirms payment with biometric
4. Done - 15 second total checkout time

### Journey 3: Payment Failure Recovery

**As a** customer whose Open Banking payment fails
**I'd like to** easily switch to a backup payment method
**So that** I don't lose my ticket selection

**Flow:**
1. Customer initiates Open Banking payment
2. Payment times out (bank app doesn't respond)
3. System shows error: "Payment not completed. Try again or use card?"
4. Customer selects "Use card instead"
5. Checkout continues with card payment flow

## Technical Considerations

**API Integration:**
- TrueLayer REST API v3 for payment initiation
- Webhook integration for payment status updates
- OAuth 2.0 for secure authentication flow

**Architecture:**
- Service: New `OpenBankingPaymentService` in payment microservices
- Architectural Decision Record (ADR): Use event-driven architecture for payment confirmations
- Miro diagram: [Link to payment flow diagram]
- Routing: All Open Banking requests route through UK payment gateway instance

**Performance:**
- Payment authorization must complete in <60 seconds
- Database: Add `payment_provider` enum value for 'open_banking'
- Pipeline: Real-time payment status webhooks processed via Kafka

**Technical Specs:**
- RFC: [RFC-2025-001] Open Banking Payment Integration
- Spike: 2-day technical spike completed Q1 to validate TrueLayer API
- Flow: Payment initiation → Bank auth → Webhook confirmation → Order processing

**Data Flow:**
```
Customer → Checkout → TrueLayer API → Bank
                         ↓
                    Webhook (async)
                         ↓
              Payment Service → Order Service
```

## Open Questions

| Question | Owner | Date Asked | Date Answered | Notes |
|----------|-------|------------|---------------|-------|
| Do we support all UK banks or start with top 10? | Product | 2025-02-10 | 2025-02-12 | Start with top 10 (covers 87% market) |
| What happens if webhook fails to deliver? | Engineering | 2025-02-10 | TBC | Need retry mechanism - spike needed |
| Can customers save bank preference for future? | Product | 2025-02-11 | TBC | Legal review needed for GDPR |
| What's the refund SLA for Open Banking? | Finance | 2025-02-11 | 2025-02-13 | TrueLayer guarantees 24hr refund processing |
| Do we need separate compliance approval for NI? | Legal | 2025-02-12 | TBC | Awaiting FCA guidance |

## Edge Cases

**Payment Failures:**
- What if customer abandons bank login mid-flow? → Timeout after 5 min, return to checkout
- What if bank API is down? → Fallback to card payment, show "Bank payments temporarily unavailable"
- What if payment succeeds but webhook never arrives? → Polling mechanism checks status after 2 min

**Error Scenarios:**
- Edge case: Customer has insufficient funds → Bank declines, clear error message, offer card payment
- Exception: TrueLayer API rate limit exceeded → Queue requests, inform customer of delay
- Failure mode: Payment confirmed but order service fails → Idempotent order creation with retry

**Multi-Market Edge Cases:**
- What if UK customer tries to pay from EU bank? → Block payment, show supported banks only
- What if customer uses VPN showing different country? → Use billing address country for bank selection

## Security & Privacy

**GDPR Compliance:**
- No bank credentials stored on our servers (handled by TrueLayer)
- Payment tokens expire after 24 hours
- Customer consent captured before bank redirect
- Data protection: Only transaction ID and status stored

**PCI Compliance:**
- Out of scope - no card data handled in Open Banking flow
- TrueLayer is FCA authorized Payment Institution

**Legal & Regulatory:**
- FCA compliance via TrueLayer's TPP (Third Party Provider) license
- PSRs (Payment Services Regulations) 2017 compliance
- Strong Customer Authentication (SCA) required per PSD2
- EU regulations: Phase 2 will require PSD2 compliance across EU

**Privacy:**
- CCPA not applicable (UK only Phase 1)
- UK GDPR Article 6(1)(b) - processing necessary for contract
- CMA (Competition and Markets Authority) Open Banking standards compliance

**Security Measures:**
- OAuth 2.0 with PKCE for secure authorization
- TLS 1.3 for all API communications
- Webhook signature validation to prevent spoofing

## Dependencies

**External Dependencies:**
- Prerequisite: TrueLayer merchant account setup (Week 1)
- Requires: FCA compliance sign-off from Legal (Week 2)
- Blocked by: Finance system API endpoint for reconciliation (Week 3)
- Depends on: UK payment gateway infrastructure upgrade (parallel workstream)

**Internal Dependencies:**
- Engineering: Payment service refactor to support multiple providers
- Design: UI/UX designs for bank selection screen (Week 1)
- QA: Test bank accounts from TrueLayer sandbox (immediate)

**Third-Party:**
- TrueLayer API v3 GA availability (confirmed: available now)
- Bank API uptime SLA agreements (in progress)

## Timeline

**Phase 1 - UK Launch:**
- Sprint 1-2 (Weeks 1-4): TrueLayer integration & sandbox testing
- Sprint 3 (Weeks 5-6): Mobile and desktop implementation
- Sprint 4 (Weeks 7-8): QA, security review, staging deployment
- Milestone: Beta launch to 5% UK customers (Week 9)
- Milestone: Full UK rollout (Week 12)
- Deadline: Q2 2025 end for 100% availability

**Phase 2 - EU Expansion (TBC):**
- Sprint 5-6 (Q3 2025): SEPA integration planning
- Milestone: EU pilot market selection (Q3 2025)
- Phase 2 tier: High priority pending Phase 1 success

## Out of Scope

**Deprioritized Requirements:**

| Requirement | Market | Release Phase | Priority Tier |
|-------------|--------|---------------|---------------|
| Recurring payments | UK | Phase 2 | Medium |
| EU SEPA payments | EU | Phase 2 | High (pending Phase 1) |
| Business accounts | UK | Phase 3 | Low |
| Payment analytics dashboard | UK | Phase 1 | Low (can ship without) |
| Custom payment limits | UK | Phase 2 | Medium |
| Open Banking refunds | UK | Phase 1 | Low (manual process acceptable) |

**Future Releases:**
- Phase 2: EU market expansion (Q3 2025)
- Phase 3: Recurring Open Banking payments (Q4 2025)
- Out of immediate scope: Real-time payment analytics

---

**Document Version:** 1.0  
**Last Updated:** February 15, 2025  
**Owner:** Product Team  
**Stakeholders:** Engineering, Finance, Legal, Marketing