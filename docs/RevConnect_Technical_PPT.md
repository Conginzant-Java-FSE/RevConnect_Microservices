# RevConnect - Technical Deep-Dive Presentation

---

# SLIDE 1: Title

## RevConnect - Social Media Platform
### Complete Technical Documentation

- **Backend:** Spring Boot 3.2 + Java 17
- **Frontend:** Angular 17+ + TypeScript
- **Database:** MySQL 8.0 (Dockerized)
- **Architecture:** Microservices

---

# SLIDE 2: Microservices Architecture

## Services Overview

| Service | Port | Purpose |
|---------|------|---------|
| user-service | 8081 | Authentication, profiles, settings |
| post-service | 8082 | Posts, stories, scheduling |
| feed-service | 8083 | Personalized feed |
| interaction-service | 8084 | Likes, comments, analytics |
| connection-service | 8085 | Follow/unfollow |
| notification-service | 8086 | Notifications, DMs |
| api-gateway | 8080 | Request routing |
| eureka-server | 8761 | Service discovery |
| config-server | 8888 | Configuration |

## Technical Terms

**Microservices**: Small, independent services communicating via REST APIs
**Service Discovery**: Services find each other by name using Eureka
**API Gateway**: Single entry point routing requests to services

---

# SLIDE 3: Eureka Service Discovery

## How It Works

1. Service starts → Registers with Eureka
2. Every 30 seconds → Sends heartbeat
3. Need another service → Query Eureka
4. Eureka returns → Available instances

## Technical Terms

**@EnableEurekaServer**: Activates Eureka registry server
**@EnableDiscoveryClient**: Registers service with Eureka
**Heartbeat**: Periodic signal confirming service is alive
**Load Balancing**: Distributes requests across instances

---

# SLIDE 4: API Gateway & Routing

## Spring Cloud Gateway

**Purpose**: Single entry point for all requests

## Technical Terms

**GlobalFilter**: Intercepts ALL requests passing through gateway
**Route Predicate**: Condition determining which service handles request
**lb://service-name**: Load-balanced URI using Eureka lookup
**Circuit Breaker**: Prevents cascading failures when service is down

---

# SLIDE 5: Authentication - BCrypt Password Hashing

## What is BCrypt?

A **one-way cryptographic hash function** designed for password storage.

## How It Works

```
Input: "mypassword123"
Output: "$2a$10$N9qo8uLOickgx2ZMRZoMyeIjZAgcfl7p92ldGxad68LJZdL17lhWy"
        └─┬─┘└┬┘└────────────────────┬────────────────────────────────┘
          │   │                      │
       Version Cost              Salt + Hash
```

## Technical Terms

**One-way Hash**: Cannot reverse hash to get original password
**Salt**: Random data added before hashing (22 characters)
**Cost Factor**: 10 = 2^10 = 1024 hashing iterations
**Why Slow?**: Intentionally slow to prevent brute-force attacks

## Code Implementation

```java
// Configuration
@Bean
public PasswordEncoder passwordEncoder() {
    return new BCryptPasswordEncoder();
}

// Registration - Hash password
user.setPassword(passwordEncoder.encode(request.getPassword()));

// Login - Verify password
passwordEncoder.matches(inputPassword, storedHash); // returns true/false
```

---

# SLIDE 6: Authentication - JWT Token

## What is JWT (JSON Web Token)?

A compact, URL-safe token for securely transmitting information.

## JWT Structure

```
eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJqb2huIiwidXNlcklkIjoxfQ.signature
└────────┬────────┘ └──────────────┬──────────────┘ └────┬────┘
       HEADER                   PAYLOAD               SIGNATURE
```

## Technical Terms

**Header**: Algorithm (HS256) and token type (JWT)
**Payload (Claims)**: Data stored in token
  - **sub**: Subject (username)
  - **userId**: Custom claim (user ID)
  - **iat**: Issued at timestamp
  - **exp**: Expiration timestamp
**Signature**: HMAC-SHA256 hash of header + payload + secret key

## Code Implementation

```java
// Generate Token
return Jwts.builder()
    .subject(user.getUsername())           // "sub" claim
    .claim("userId", user.getId())         // Custom claim
    .issuedAt(new Date())                  // "iat" claim
    .expiration(expiryDate)                // "exp" claim
    .signWith(getSigningKey())             // HMAC-SHA256 signature
    .compact();

// Validate Token
Jwts.parser()
    .verifyWith(getSigningKey())
    .build()
    .parseSignedClaims(token);
```

## Technical Terms

**HMAC-SHA256**: Hash-based Message Authentication Code using SHA-256
**Stateless**: Server doesn't store session; token contains all info
**Secret Key**: Only server knows; used to sign and verify tokens

---

# SLIDE 7: Gateway Authentication Filter

## Request Flow

```
Request with JWT → Gateway Filter → Extract userId → Add X-User-Id Header → Route to Service
```

## Technical Terms

**GlobalFilter**: Spring interface for gateway-wide filters
**ServerWebExchange**: Represents HTTP request-response exchange
**Header Propagation**: Adding X-User-Id header for downstream services
**Mono<Void>**: Reactive type for async, non-blocking execution

## Code Implementation

```java
@Component
public class AuthenticationFilter implements GlobalFilter {
    public Mono<Void> filter(ServerWebExchange exchange, GatewayFilterChain chain) {
        String authHeader = request.getHeaders().getFirst("Authorization");
        String token = authHeader.substring(7); // Remove "Bearer "
        
        Claims claims = Jwts.parser()
            .verifyWith(getSigningKey())
            .build()
            .parseSignedClaims(token)
            .getPayload();
        
        // Add userId to request header for downstream services
        request = request.mutate()
            .header("X-User-Id", claims.get("userId").toString())
            .build();
        
        return chain.filter(exchange.mutate().request(request).build());
    }
}
```

---

# SLIDE 8: Email Verification (OTP)

## Flow

```
Register → Generate 6-digit OTP → Store in DB → Send Email → User enters OTP → Verify → Activate
```

## Technical Terms

**OTP (One-Time Password)**: Single-use code for verification
**SMTP**: Simple Mail Transfer Protocol for sending emails
**Expiry**: OTP valid for 10 minutes only

## Code Implementation

```java
// Generate OTP
private String generateOtp() {
    return String.format("%06d", new Random().nextInt(999999));
}

// Store with expiry
user.setVerificationCode(otp);
user.setVerificationCodeExpiry(LocalDateTime.now().plusMinutes(10));

// Send via SMTP
emailService.sendVerificationEmail(user.getEmail(), otp);

// Verify
if (!user.getVerificationCode().equals(inputOtp)) {
    throw new RuntimeException("Invalid OTP");
}
if (user.getVerificationCodeExpiry().isBefore(LocalDateTime.now())) {
    throw new RuntimeException("OTP expired");
}
```

---

# SLIDE 9: Post Scheduling Feature

## How Scheduled Posts Work

```
User schedules post → Saved with is_published=false → Scheduler checks every 15 seconds
→ If scheduled_at <= now → Set is_published=true
```

## Technical Terms

**@Scheduled**: Spring annotation for periodic task execution
**fixedRate**: Execute every N milliseconds
**@Transactional**: Ensures atomic database operations
**LocalDateTime**: Java date-time without timezone

## Code Implementation

```java
@Component
@EnableScheduling  // Activates scheduling
public class PostScheduler {

    @Scheduled(fixedRate = 15000) // Every 15 seconds
    @Transactional
    public void publishScheduledPosts() {
        List<Post> readyPosts = postRepository.findScheduledPostsReady(LocalDateTime.now());
        for (Post post : readyPosts) {
            post.setIsPublished(true);
            postRepository.save(post);
        }
    }
}

// Repository Query
@Query("SELECT p FROM Post p WHERE p.isPublished = false AND p.scheduledAt <= :now")
List<Post> findScheduledPostsReady(@Param("now") LocalDateTime now);
```

## Technical Terms

**JPQL**: Java Persistence Query Language (object-oriented SQL)
**@Param**: Binds method parameter to query parameter
**Polling**: Checking database periodically for ready posts

---

# SLIDE 10: Direct Messaging - WebSocket

## What is WebSocket?

A **full-duplex communication protocol** over a single TCP connection.

## Difference from HTTP

| HTTP | WebSocket |
|------|-----------|
| Request-Response | Bidirectional |
| New connection per request | Persistent connection |
| Client initiates | Either side can send |

## Technical Terms

**WebSocket**: Protocol for real-time, bidirectional communication
**STOMP**: Simple Text Oriented Messaging Protocol over WebSocket
**SockJS**: JavaScript library with WebSocket fallbacks
**Message Broker**: Routes messages to subscribers

## Architecture

```
User A Browser ←──WebSocket──→ Server ←──WebSocket──→ User B Browser
                                 │
                          Message Broker
                          /topic (broadcast)
                          /queue (point-to-point)
```

---

# SLIDE 11: WebSocket Configuration

## Code Implementation

```java
@Configuration
@EnableWebSocketMessageBroker
public class WebSocketConfig implements WebSocketMessageBrokerConfigurer {

    @Override
    public void configureMessageBroker(MessageBrokerRegistry config) {
        config.enableSimpleBroker("/topic", "/queue");  // Destinations
        config.setApplicationDestinationPrefixes("/app"); // Client sends to /app/*
        config.setUserDestinationPrefix("/user");         // User-specific queues
    }

    @Override
    public void registerStompEndpoints(StompEndpointRegistry registry) {
        registry.addEndpoint("/ws")                    // WebSocket endpoint
            .setAllowedOrigins("http://localhost:4200") // CORS
            .withSockJS();                              // Fallback support
    }
}
```

## Technical Terms

**@EnableWebSocketMessageBroker**: Activates STOMP messaging
**/topic**: Broadcast to all subscribers (one-to-many)
**/queue**: Point-to-point messaging (one-to-one)
**/app**: Prefix for messages TO the server
**SockJS**: Fallback when WebSocket not available (XHR polling)

---

# SLIDE 12: Sending Real-Time Messages

## Code Implementation

```java
@RestController
public class MessageController {
    
    private final SimpMessagingTemplate messagingTemplate;
    
    @PostMapping("/conversations/{conversationId}")
    public ResponseEntity<?> sendMessage(@PathVariable Long conversationId,
                                         @RequestBody Map<String, String> request) {
        // Save to database
        Message message = messageRepository.save(
            Message.builder()
                .senderId(userId)
                .receiverId(conversationId)
                .content(request.get("content"))
                .build()
        );
        
        // Real-time delivery via WebSocket
        messagingTemplate.convertAndSendToUser(
            conversationId.toString(),    // Target user
            "/queue/messages",            // Destination
            toMessageMap(message)         // Payload
        );
        
        return ResponseEntity.ok(ApiResponse.success("Sent", null));
    }
}
```

## Technical Terms

**SimpMessagingTemplate**: Spring's abstraction for sending STOMP messages
**convertAndSendToUser**: Sends to specific user's queue
**JSON Serialization**: Java object automatically converted to JSON

---

# SLIDE 13: Analytics Data Collection

## How Analytics Are Collected

```
User Action (Like/Comment/View) → Interaction Service → Save to DB
                                         ↓
Analytics Request → Query Repositories → Aggregate Data → Return to Frontend
```

## Technical Terms

**Repository Aggregation**: COUNT, SUM queries via Spring Data JPA
**Feign Client**: Declarative REST client for inter-service calls
**Engagement Rate**: (Likes + Comments + Shares) / Number of Posts

## Code Implementation

```java
@GetMapping("/overview")
public ResponseEntity<?> getOverview(@RequestHeader("X-User-Id") Long userId) {
    // Get user's post IDs
    List<Long> postIds = getUserPostIds(userId);
    
    // Aggregate interactions
    long totalLikes = likeRepository.countByPostIdIn(postIds);
    long totalComments = commentRepository.countByPostIdIn(postIds);
    long totalShares = shareRepository.countByPostIdIn(postIds);
    long totalViews = postViewRepository.countByPostIdIn(postIds);
    
    // Get follower count from connection-service
    var stats = connectionServiceClient.getConnectionStats(userId);
    long totalFollowers = stats.getData().get("followersCount");
    
    return ResponseEntity.ok(Map.of(
        "totalLikes", totalLikes,
        "totalComments", totalComments,
        "totalViews", totalViews,
        "totalFollowers", totalFollowers
    ));
}
```

---

# SLIDE 14: Analytics - Audience Demographics

## How Demographics Are Calculated

```
Get Follower IDs → Fetch User Details → Categorize by userType → Calculate Percentages
```

## Code Implementation

```java
@GetMapping("/audience")
public ResponseEntity<?> getAudienceDemographics(@RequestHeader("X-User-Id") Long userId) {
    // Get follower IDs from connection-service
    List<Long> followerIds = connectionServiceClient.getFollowerIds(userId);
    
    // Get user details from user-service
    List<UserResponse> users = userServiceClient.getUsersByIds(followerIds);
    
    // Categorize
    long personal = 0, creator = 0, business = 0;
    for (UserResponse u : users) {
        if ("CREATOR".equalsIgnoreCase(u.getUserType())) creator++;
        else if ("BUSINESS".equalsIgnoreCase(u.getUserType())) business++;
        else personal++;
    }
    
    return ResponseEntity.ok(Map.of(
        "personal", personal,
        "creator", creator,
        "business", business,
        "totalFollowers", followerIds.size()
    ));
}
```

## Technical Terms

**Feign Client**: Interface-based HTTP client
**@FeignClient**: Annotation declaring a Feign client
**Inter-Service Communication**: Services calling each other via REST

---

# SLIDE 15: Analytics Visualization (Frontend)

## How Charts Are Rendered

```
API Response → Angular Component → Template Binding → CSS Progress Bars
```

## Code Implementation (TypeScript)

```typescript
// Parallel API calls with forkJoin
forkJoin({
    overview: this.analyticsService.getOverview(),
    demographics: this.analyticsService.getAudienceDemographics(),
    engagement: this.analyticsService.getEngagement()
}).subscribe(results => {
    this.overview = results.overview.data;
    this.demographics = results.demographics.data;
});
```

## Code Implementation (HTML - Progress Bar Chart)

```html
<!-- Personal Account Bar -->
<div class="progress-bar">
    <div [style.width.%]="(demographics.personal / demographics.totalFollowers) * 100"
         style="background: #3b82f6;">
    </div>
</div>
<span>{{ ((demographics.personal / demographics.totalFollowers) * 100).toFixed(0) }}%</span>
```

## Technical Terms

**forkJoin**: RxJS operator executing multiple Observables in parallel
**[style.width.%]**: Angular property binding for dynamic CSS
**toFixed(0)**: JavaScript method to format number with 0 decimal places

---

# SLIDE 16: Settings - Password Change

## Flow

```
Enter Current Password → Verify with BCrypt → Hash New Password → Save to DB
```

## Code Implementation

```java
@PostMapping("/password/change")
public ResponseEntity<?> changePassword(
        @RequestHeader("X-User-Id") Long userId,
        @RequestParam String currentPassword,
        @RequestParam String newPassword) {
    
    User user = userRepository.findById(userId).orElse(null);
    
    // Verify current password
    if (!passwordEncoder.matches(currentPassword, user.getPassword())) {
        return ResponseEntity.ok(ApiResponse.error("Current password is incorrect"));
    }
    
    // Validate new password
    if (newPassword.length() < 6) {
        return ResponseEntity.ok(ApiResponse.error("Password must be at least 6 characters"));
    }
    
    // Hash and save new password
    user.setPassword(passwordEncoder.encode(newPassword));
    userRepository.save(user);
    
    return ResponseEntity.ok(ApiResponse.success("Password changed", null));
}
```

## Technical Terms

**passwordEncoder.matches()**: Compares plaintext to BCrypt hash
**passwordEncoder.encode()**: Creates new BCrypt hash with random salt

---

# SLIDE 17: Settings - Account Deactivation vs Deletion

## Comparison

| Deactivation | Deletion |
|--------------|----------|
| Soft disable | Permanent removal |
| Data preserved | Data deleted |
| Can reactivate | Irreversible |
| Sets emailVerified=false | Removes from DB |

## Code Implementation

```java
// DEACTIVATE (Soft)
@PostMapping("/account/deactivate")
public ResponseEntity<?> deactivateAccount(@RequestHeader("X-User-Id") Long userId) {
    User user = userRepository.findById(userId).orElse(null);
    user.setEmailVerified(false);  // Soft disable
    userRepository.save(user);
    return ResponseEntity.ok(ApiResponse.success("Account deactivated", null));
}

// DELETE (Hard)
@DeleteMapping("/account")
public ResponseEntity<?> deleteAccount(
        @RequestHeader("X-User-Id") Long userId,
        @RequestParam String password) {
    User user = userRepository.findById(userId).orElse(null);
    
    // Require password confirmation
    if (!passwordEncoder.matches(password, user.getPassword())) {
        return ResponseEntity.ok(ApiResponse.error("Password incorrect"));
    }
    
    userRepository.delete(user);  // Permanent removal
    return ResponseEntity.ok(ApiResponse.success("Account deleted", null));
}
```

## Technical Terms

**Soft Delete**: Setting a flag instead of removing record
**Hard Delete**: Permanently removing record from database
**CASCADE**: Related records (posts, comments) also deleted

---

# SLIDE 18: Privacy Settings (Public/Private)

## Difference

| Public | Private |
|--------|---------|
| Anyone can view profile | Followers only |
| Instant follow | Follow requests need approval |
| Discoverable in search | Limited visibility |

## Code Implementation

```java
// Privacy Enum
public enum Privacy {
    PUBLIC,
    PRIVATE
}

// Update Privacy
@PutMapping("/privacy")
public ResponseEntity<?> updatePrivacy(
        @RequestHeader("X-User-Id") Long userId,
        @RequestBody Map<String, Object> settings) {
    User user = userRepository.findById(userId).orElse(null);
    String privacyVal = (String) settings.get("privacy");
    user.setPrivacy(Privacy.valueOf(privacyVal.toUpperCase()));
    userRepository.save(user);
    return ResponseEntity.ok(ApiResponse.success("Privacy updated", null));
}

// Follow Request (Private Account)
ConnectionStatus status = ConnectionStatus.PENDING;  // Requires approval
Connection connection = Connection.builder()
    .followerId(currentUserId)
    .followingId(userId)
    .status(status)
    .build();
connectionRepository.save(connection);
```

## Technical Terms

**Enum**: Fixed set of constants (PUBLIC, PRIVATE)
**valueOf()**: Converts string to enum value
**PENDING Status**: Follow request awaiting approval

---

# SLIDE 19: Database Architecture

## Database Per Service Pattern

```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│ mysql-user  │  │ mysql-post  │  │ mysql-      │
│ Port: 3307  │  │ Port: 3308  │  │ interaction │
│ user_db     │  │ post_db     │  │ Port: 3309  │
└─────────────┘  └─────────────┘  └─────────────┘
```

## Technical Terms

**Docker Volume**: Persistent storage outside container
**JPA (Java Persistence API)**: ORM specification
**Hibernate**: JPA implementation
**@Entity**: Marks class as database table
**@Id @GeneratedValue**: Auto-increment primary key

## Code Implementation

```java
@Entity
@Table(name = "users")
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(unique = true, nullable = false)
    private String username;
    
    @Enumerated(EnumType.STRING)
    private Privacy privacy;
}
```

---

# SLIDE 20: Frontend Architecture (Angular)

## Structure

```
src/app/
├── core/
│   ├── services/       # API calls (auth, post, analytics)
│   ├── interceptors/   # HTTP interceptors (add JWT)
│   └── guards/         # Route protection
├── features/
│   ├── feed/           # Feed page component
│   ├── profile/        # Profile page
│   └── analytics/      # Analytics dashboard
└── shared/
    └── components/     # Reusable UI components
```

## Technical Terms

**HTTP Interceptor**: Middleware that modifies all HTTP requests
**Observable**: RxJS async data stream
**ChangeDetectorRef**: Triggers UI updates
**Route Guard**: Protects routes from unauthorized access

## Code Implementation (Interceptor)

```typescript
export const authInterceptor: HttpInterceptorFn = (req, next) => {
    const token = localStorage.getItem('token');
    if (token && !req.url.includes('/api/auth/')) {
        req = req.clone({
            setHeaders: { Authorization: `Bearer ${token}` }
        });
    }
    return next(req);
};
```

---

# SLIDE 21: Summary - Complete Technical Stack

| Layer | Technology | Key Terms |
|-------|------------|-----------|
| **Auth** | BCrypt + JWT | Hashing, HMAC-SHA256, Claims |
| **Gateway** | Spring Cloud Gateway | GlobalFilter, Predicates, Circuit Breaker |
| **Discovery** | Netflix Eureka | Service Registry, Heartbeat |
| **Messaging** | WebSocket + STOMP | Full-duplex, Message Broker |
| **Scheduling** | @Scheduled | fixedRate, Polling |
| **Database** | MySQL + JPA | Entity, Repository, JPQL |
| **Frontend** | Angular + RxJS | Observable, Interceptor |
| **Container** | Docker Compose | Volume, Network |

---

# END OF PRESENTATION
