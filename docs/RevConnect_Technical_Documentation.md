# RevConnect - Technical Documentation & Feature Explanation

## Presentation: Complete Technical Deep-Dive

---

# SLIDE 1: Title Slide

## RevConnect - Social Media Platform
### Complete Technical Documentation
**Microservices Architecture with Spring Boot & Angular**

---

# SLIDE 2: Technology Stack Overview

## Backend Technologies
| Technology | Purpose | Technical Details |
|------------|---------|-------------------|
| **Java 17** | Core Language | LTS version with modern features (records, sealed classes) |
| **Spring Boot 3.2** | Application Framework | Auto-configuration, embedded Tomcat server |
| **Spring Cloud** | Microservices Infrastructure | Service discovery, configuration management |
| **Spring Security** | Authentication & Authorization | Filter-based security, stateless sessions |
| **Spring Data JPA** | Database Access | ORM with Hibernate, repository pattern |
| **MySQL 8.0** | Relational Database | ACID compliance, InnoDB storage engine |

## Frontend Technologies
| Technology | Purpose |
|------------|---------|
| **Angular 17+** | SPA Framework with Signals |
| **TypeScript** | Type-safe JavaScript |
| **RxJS** | Reactive programming with Observables |
| **TailwindCSS** | Utility-first CSS framework |

---

# SLIDE 3: Microservices Architecture

## Service Discovery Pattern

```
┌─────────────────────────────────────────────────────────────┐
│                    EUREKA SERVER (Port 8761)                │
│         Netflix Eureka - Service Registry & Discovery       │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│ user-service  │    │ post-service  │    │ connection-   │
│   (8081)      │    │   (8082)      │    │   service     │
│               │    │               │    │   (8085)      │
└───────────────┘    └───────────────┘    └───────────────┘
```

### Technical Terms Explained:

**1. @EnableEurekaServer**
- Annotation that activates Netflix Eureka Server
- Creates a service registry where all microservices register themselves
- Enables service discovery - services find each other by name, not IP

**2. @EnableDiscoveryClient**
- Annotation on each microservice
- Registers the service with Eureka on startup
- Sends heartbeats every 30 seconds to confirm availability

**3. Service Registry**
- Central database of all running service instances
- Stores: service name, IP address, port, health status
- Enables load balancing across multiple instances

---

# SLIDE 4: API Gateway Pattern

## Spring Cloud Gateway

```
┌──────────────────────────────────────────────────────────────┐
│                   API GATEWAY (Port 8080)                    │
│              Single Entry Point for All Requests             │
└──────────────────────────────────────────────────────────────┘
                              │
    ┌─────────────┬───────────┼───────────┬─────────────┐
    ▼             ▼           ▼           ▼             ▼
┌────────┐  ┌──────────┐  ┌────────┐  ┌──────────┐  ┌────────┐
│ /api/  │  │ /api/    │  │ /api/  │  │ /api/    │  │ /api/  │
│ users  │  │ posts    │  │ feed   │  │ messages │  │connect │
└────────┘  └──────────┘  └────────┘  └──────────┘  └────────┘
```

### Technical Terms:

**1. GlobalFilter**
- Interface implemented by AuthenticationFilter
- Intercepts ALL requests passing through the gateway
- Executes before routing to downstream services

**2. Route Predicates**
- Conditions that determine which service handles a request
- Example: `Path=/api/posts/**` routes to post-service
- Supports patterns: exact match, wildcards, regex

**3. Load Balancer (lb://)**
- `uri: lb://post-service` - "lb" means load-balanced
- Automatically distributes requests across service instances
- Uses Round-Robin algorithm by default

**4. Circuit Breaker (Resilience4j)**
- Prevents cascading failures when a service is down
- States: CLOSED (normal), OPEN (failing), HALF_OPEN (testing)
- Falls back to FallbackController when service unavailable

---

# SLIDE 5: Authentication Flow - Registration

## User Registration Technical Flow

```
┌──────────┐     ┌───────────┐     ┌─────────────┐     ┌──────────┐
│ Frontend │────▶│ API       │────▶│ User        │────▶│ MySQL    │
│ Angular  │     │ Gateway   │     │ Service     │     │ Database │
└──────────┘     └───────────┘     └─────────────┘     └──────────┘
     │                                    │
     │                                    ▼
     │                           ┌─────────────────┐
     │                           │ BCrypt Password │
     │                           │ Hashing         │
     │                           └─────────────────┘
     │                                    │
     │                                    ▼
     │                           ┌─────────────────┐
     │◀──────────────────────────│ JWT Token       │
     │         OTP Email         │ Generation      │
     │                           └─────────────────┘
```

### Technical Terms Explained:

**1. BCrypt Password Hashing**
```java
@Bean
public PasswordEncoder passwordEncoder() {
    return new BCryptPasswordEncoder();
}
```
- **What it is**: One-way cryptographic hash function
- **How it works**: Converts password "mypassword123" → "$2a$10$N9qo8uLOickgx2ZMRZoMye..."
- **Salt**: Random data added to password before hashing (prevents rainbow table attacks)
- **Cost Factor**: 10 rounds of hashing (2^10 = 1024 iterations)
- **Why BCrypt**: Intentionally slow to prevent brute-force attacks

**2. OTP (One-Time Password)**
```java
private String generateOtp() {
    return String.format("%06d", new Random().nextInt(999999));
}
```
- 6-digit random number for email verification
- Expires after 10 minutes (stored in `verification_code_expiry`)
- Sent via SMTP to user's email address

**3. SMTP (Simple Mail Transfer Protocol)**
- Protocol for sending emails
- Configuration: smtp.gmail.com:587
- Uses TLS encryption for secure transmission

---

# SLIDE 6: Authentication Flow - Login & JWT

## JWT (JSON Web Token) Authentication

```
┌─────────────────────────────────────────────────────────────────┐
│                        JWT TOKEN STRUCTURE                       │
├─────────────────────────────────────────────────────────────────┤
│  HEADER          │  PAYLOAD           │  SIGNATURE              │
│  {               │  {                 │                         │
│    "alg":"HS256",│    "sub":"john",   │  HMACSHA256(            │
│    "typ":"JWT"   │    "userId": 1,    │    base64(header) +     │
│  }               │    "iat": 17...,   │    base64(payload),     │
│                  │    "exp": 17...    │    secret_key           │
│                  │  }                 │  )                      │
└─────────────────────────────────────────────────────────────────┘
```

### Technical Terms Explained:

**1. JWT (JSON Web Token)**
- Compact, URL-safe token for secure information transmission
- Self-contained: contains all user info needed for authentication
- Stateless: server doesn't store session data

**2. HMAC-SHA256 (HS256)**
```java
.signWith(getSigningKey())  // Uses HMAC-SHA256
```
- **HMAC**: Hash-based Message Authentication Code
- **SHA256**: Secure Hash Algorithm producing 256-bit hash
- Combines secret key with message to create signature
- Only server with secret key can create/verify tokens

**3. Token Claims**
```java
.subject(userDetails.getUsername())     // "sub" claim
.claim("userId", user.getId())          // Custom claim
.issuedAt(now)                          // "iat" claim
.expiration(expiryDate)                 // "exp" claim
```
- **sub (subject)**: Who the token is about (username)
- **iat (issued at)**: When token was created
- **exp (expiration)**: When token expires
- **Custom claims**: Additional data (userId)

**4. Token Validation Flow**
```java
public boolean validateToken(String token) {
    Jwts.parser()
        .verifyWith(getSigningKey())
        .build()
        .parseSignedClaims(token);
}
```
- Verifies signature matches
- Checks expiration time
- Throws JwtException if invalid

---

# SLIDE 7: API Gateway Authentication Filter

## Request Authentication Flow

```
┌──────────┐    ┌─────────────────────────────────────────────┐
│ Request  │───▶│           AuthenticationFilter              │
│ with JWT │    │                                             │
└──────────┘    │  1. Extract "Authorization: Bearer xxx"     │
                │  2. Parse JWT token                         │
                │  3. Validate signature with secret key      │
                │  4. Extract userId from claims              │
                │  5. Add "X-User-Id" header to request       │
                └─────────────────────────────────────────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │ Downstream Service  │
                         │ receives X-User-Id  │
                         │ header              │
                         └─────────────────────┘
```

### Technical Terms:

**1. GlobalFilter Interface**
- Spring Cloud Gateway filter that processes ALL requests
- Ordered by `getOrder()` method (-1 = highest priority)
- Reactive: uses `Mono<Void>` for non-blocking execution

**2. ServerWebExchange**
- Represents the HTTP request-response exchange
- Immutable: use `mutate()` to create modified copy
- Contains request, response, and attributes

**3. Header Propagation**
```java
request = request.mutate()
    .header("X-User-Id", userIdStr)
    .build();
```
- Adds custom header to downstream request
- Services use `@RequestHeader("X-User-Id")` to read it
- Eliminates need for each service to parse JWT

---

# SLIDE 8: Post Scheduling Feature

## Scheduled Post Publishing System

```
┌─────────────────────────────────────────────────────────────────┐
│                    POST SCHEDULING FLOW                          │
└─────────────────────────────────────────────────────────────────┘

1. USER SCHEDULES POST
   ┌──────────┐     ┌──────────────┐     ┌──────────────┐
   │ Frontend │────▶│ POST /api/   │────▶│ Save to DB   │
   │ DateTime │     │ posts/       │     │ is_published │
   │ Picker   │     │ schedule     │     │ = false      │
   └──────────┘     └──────────────┘     └──────────────┘

2. SCHEDULER RUNS EVERY 15 SECONDS
   ┌──────────────────────────────────────────────────────┐
   │              @Scheduled(fixedRate = 15000)           │
   │                                                      │
   │  SELECT * FROM posts                                 │
   │  WHERE is_published = false                          │
   │  AND scheduled_at <= NOW()                           │
   │                                                      │
   │  → Set is_published = true for matching posts        │
   └──────────────────────────────────────────────────────┘
```

### Technical Terms Explained:

**1. @Scheduled Annotation**
```java
@Scheduled(fixedRate = 15000) // 15 seconds in milliseconds
@Transactional
public void publishScheduledPosts() {
    List<Post> readyPosts = postRepository.findScheduledPostsReady(LocalDateTime.now());
    for (Post post : readyPosts) {
        post.setIsPublished(true);
        postRepository.save(post);
    }
}
```
- **fixedRate**: Execute every N milliseconds regardless of previous execution time
- **fixedDelay**: Wait N milliseconds AFTER previous execution completes
- **cron**: Complex scheduling like "0 0 9 * * MON" (9 AM every Monday)

**2. @EnableScheduling**
- Activates Spring's scheduled task execution
- Creates a TaskScheduler bean
- Default: single-threaded executor

**3. @Transactional**
- Ensures database operations are atomic
- All changes commit together or rollback on error
- Prevents partial updates

**4. LocalDateTime**
- Java 8+ date-time without timezone
- Used for scheduling comparison
- Format: "2024-03-18T15:30:00"

**5. JPQL Query**
```java
@Query("SELECT p FROM Post p WHERE p.isPublished = false AND p.scheduledAt <= :now")
List<Post> findScheduledPostsReady(@Param("now") LocalDateTime now);
```
- **JPQL**: Java Persistence Query Language
- Object-oriented query language for JPA entities
- `:now` is a named parameter bound at runtime

---

# SLIDE 9: Direct Messaging - WebSocket Architecture

## Real-Time Messaging System

```
┌─────────────────────────────────────────────────────────────────┐
│                    WEBSOCKET ARCHITECTURE                        │
└─────────────────────────────────────────────────────────────────┘

┌──────────┐         ┌─────────────────┐         ┌──────────┐
│  User A  │◀───────▶│  WebSocket      │◀───────▶│  User B  │
│ Browser  │   WS    │  Server         │   WS    │ Browser  │
└──────────┘         │  (STOMP)        │         └──────────┘
                     └─────────────────┘
                            │
                     ┌──────┴──────┐
                     │   Message   │
                     │   Broker    │
                     │ /topic      │
                     │ /queue      │
                     └─────────────┘
```

### Technical Terms Explained:

**1. WebSocket Protocol**
- Full-duplex communication channel over single TCP connection
- Unlike HTTP: persistent connection, bidirectional
- Starts with HTTP handshake, then upgrades to WebSocket
- URL: `ws://localhost:8086/ws` or `wss://` for secure

**2. STOMP (Simple Text Oriented Messaging Protocol)**
```java
@EnableWebSocketMessageBroker
public class WebSocketConfig implements WebSocketMessageBrokerConfigurer {
```
- Text-based messaging protocol over WebSocket
- Defines message format: CONNECT, SUBSCRIBE, SEND, MESSAGE
- Frame-based: each message has command, headers, body

**3. SockJS**
```java
registry.addEndpoint("/ws")
    .setAllowedOrigins("http://localhost:4200")
    .withSockJS();
```
- JavaScript library providing WebSocket-like API
- Fallback transports: XHR streaming, XHR polling, iframe
- Ensures compatibility with older browsers

**4. Message Broker Configuration**
```java
config.enableSimpleBroker("/topic", "/queue");
config.setApplicationDestinationPrefixes("/app");
config.setUserDestinationPrefix("/user");
```
- **/topic**: Broadcast to all subscribers (one-to-many)
- **/queue**: Point-to-point messaging (one-to-one)
- **/app**: Prefix for messages TO the server
- **/user**: Prefix for user-specific destinations

**5. SimpMessagingTemplate**
```java
messagingTemplate.convertAndSendToUser(
    conversationId.toString(), 
    "/queue/messages", 
    toMessageMap(message)
);
```
- Spring's abstraction for sending STOMP messages
- `convertAndSendToUser`: Sends to specific user's queue
- Automatically serializes Java objects to JSON

---

# SLIDE 10: Analytics Data Collection

## Analytics System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    ANALYTICS DATA FLOW                           │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│ User Actions │────▶│ Interaction  │────▶│ Analytics    │
│ Like/Comment │     │ Service      │     │ Controller   │
│ Share/View   │     │ (Records)    │     │ (Aggregates) │
└──────────────┘     └──────────────┘     └──────────────┘
                                                 │
                     ┌───────────────────────────┤
                     ▼                           ▼
              ┌─────────────┐            ┌─────────────┐
              │ Feign Call  │            │ Repository  │
              │ to other    │            │ Queries     │
              │ services    │            │ (COUNT,SUM) │
              └─────────────┘            └─────────────┘
```

### Technical Terms Explained:

**1. Repository Aggregation Methods**
```java
long countByPostIdIn(List<Long> postIds);  // COUNT query
long countByPostId(Long postId);            // Single post count
```
- Spring Data JPA derives SQL from method name
- `countBy...`: Generates `SELECT COUNT(*) FROM ...`
- `In`: Generates `WHERE column IN (...)`

**2. Feign Client (Declarative REST Client)**
```java
@FeignClient(name = "connection-service")
public interface ConnectionServiceClient {
    @GetMapping("/api/connections/{userId}/follower-ids")
    List<Long> getFollowerIds(@PathVariable Long userId);
}
```
- Declarative HTTP client for microservices
- Interface-based: Spring generates implementation
- Integrates with Eureka for service discovery
- Automatic load balancing

**3. Inter-Service Communication**
```
Analytics Controller
       │
       ├──▶ ConnectionServiceClient.getFollowerIds()
       │         └──▶ connection-service (via Eureka)
       │
       ├──▶ PostServiceClient.getUserPosts()
       │         └──▶ post-service (via Eureka)
       │
       └──▶ UserServiceClient.getUsersByIds()
                 └──▶ user-service (via Eureka)
```

**4. Engagement Rate Calculation**
```java
long likes = likeRepository.countByPostIdIn(postIds);
long comments = commentRepository.countByPostIdIn(postIds);
long shares = shareRepository.countByPostIdIn(postIds);
totalInteractions = likes + comments + shares;
engagementRate = (double) totalInteractions / postIds.size();
```
- Formula: (Total Interactions) / (Number of Posts)
- Measures average engagement per post

---

# SLIDE 11: Analytics Dashboard Visualization

## Frontend Chart Implementation

```
┌─────────────────────────────────────────────────────────────────┐
│                    CHART RENDERING FLOW                          │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│ Analytics    │────▶│ forkJoin()   │────▶│ Template     │
│ Service      │     │ Parallel     │     │ Binding      │
│ HTTP Calls   │     │ Requests     │     │ [style.width]│
└──────────────┘     └──────────────┘     └──────────────┘
```

### Technical Terms Explained:

**1. RxJS forkJoin**
```typescript
forkJoin({
    overview: this.analyticsService.getOverview(),
    demographics: this.analyticsService.getAudienceDemographics(),
    engagement: this.analyticsService.getEngagement()
}).subscribe(results => {
    this.overview = results.overview.data;
    this.demographics = results.demographics.data;
});
```
- Executes multiple Observables in parallel
- Waits for ALL to complete before emitting
- Returns object with all results

**2. CSS-Based Progress Bars**
```html
<div [style.width.%]="(personal / totalFollowers) * 100"
     style="background: var(--accent-primary);">
</div>
```
- Dynamic width binding based on percentage
- No external charting library needed
- CSS variables for theming

**3. Audience Demographics Calculation**
```java
for (UserResponse u : users) {
    if ("CREATOR".equalsIgnoreCase(u.getUserType())) {
        creator++;
    } else if ("BUSINESS".equalsIgnoreCase(u.getUserType())) {
        business++;
    } else {
        personal++;  // Default: PERSONAL/STANDARD
    }
}
```
- Categorizes followers by account type
- Returns counts for pie/bar chart display

**4. Safe Defaults (NaN Prevention)**
```typescript
this.audienceDemographics = {
    personal: d.personal ?? 0,
    creator: d.creator ?? 0,
    business: d.business ?? 0,
    totalFollowers: d.totalFollowers ?? 0
};
```
- Nullish coalescing operator (`??`)
- Prevents NaN when dividing by undefined
- Ensures chart always renders

---

# SLIDE 12: Settings - Password Management

## Password Change Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    PASSWORD CHANGE FLOW                          │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│ User Input   │────▶│ Verify       │────▶│ Hash New     │
│ Current +    │     │ Current      │     │ Password     │
│ New Password │     │ Password     │     │ with BCrypt  │
└──────────────┘     └──────────────┘     └──────────────┘
                            │
                     ┌──────┴──────┐
                     │ BCrypt      │
                     │ .matches()  │
                     └─────────────┘
```

### Technical Terms Explained:

**1. Password Verification**
```java
if (!passwordEncoder.matches(currentPassword, user.getPassword())) {
    return ResponseEntity.ok(ApiResponse.error("Current password is incorrect"));
}
```
- `matches(rawPassword, encodedPassword)`: Compares plaintext to hash
- BCrypt extracts salt from stored hash
- Re-hashes input with same salt and compares

**2. Password Encoding**
```java
user.setPassword(passwordEncoder.encode(newPassword));
```
- Generates new random salt
- Hashes password with salt
- Stores: `$2a$10$` + salt + hash

**3. Minimum Password Length**
```java
if (newPassword == null || newPassword.length() < 6) {
    return ResponseEntity.ok(ApiResponse.error("New password must be at least 6 characters"));
}
```
- Server-side validation
- Prevents weak passwords

---

# SLIDE 13: Settings - Account Management

## Account Deactivation vs Deletion

```
┌─────────────────────────────────────────────────────────────────┐
│                    ACCOUNT MANAGEMENT                            │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────┐     ┌─────────────────────────┐
│     DEACTIVATE          │     │       DELETE            │
├─────────────────────────┤     ├─────────────────────────┤
│ • Soft disable          │     │ • Permanent removal     │
│ • Set emailVerified=    │     │ • Requires password     │
│   false                 │     │ • Deletes from DB       │
│ • Can reactivate on     │     │ • CASCADE deletes       │
│   next login            │     │   related data          │
│ • Data preserved        │     │ • Irreversible          │
└─────────────────────────┘     └─────────────────────────┘
```

### Technical Terms Explained:

**1. Soft Delete (Deactivation)**
```java
@PostMapping("/account/deactivate")
public ResponseEntity<ApiResponse<Void>> deactivateAccount(@RequestHeader("X-User-Id") Long userId) {
    User user = userRepository.findById(userId).orElse(null);
    user.setEmailVerified(false);  // Soft disable
    userRepository.save(user);
}
```
- Sets flag instead of deleting record
- Data remains in database
- Can be reversed

**2. Hard Delete**
```java
@DeleteMapping("/account")
public ResponseEntity<ApiResponse<Void>> deleteAccount(
        @RequestHeader("X-User-Id") Long userId,
        @RequestParam String password) {
    if (!passwordEncoder.matches(password, user.getPassword())) {
        return ResponseEntity.ok(ApiResponse.error("Password is incorrect"));
    }
    userRepository.delete(user);  // Permanent removal
}
```
- Removes record from database
- Requires password confirmation
- Triggers CASCADE delete for related data

**3. Reactivation on Login**
```java
// In AuthService.login()
if (!Boolean.TRUE.equals(user.getEmailVerified()) && user.getVerificationCode() == null) {
    user.setEmailVerified(true);  // Auto-reactivate
    userRepository.save(user);
}
```
- Checks if account was deactivated (not pending OTP)
- Automatically reactivates on successful login

---

# SLIDE 14: Privacy Settings

## Public vs Private Account

```
┌─────────────────────────────────────────────────────────────────┐
│                    PRIVACY MODES                                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────┐     ┌─────────────────────────┐
│       PUBLIC            │     │       PRIVATE           │
├─────────────────────────┤     ├─────────────────────────┤
│ • Anyone can view       │     │ • Followers only        │
│   profile & posts       │     │ • Follow requests       │
│ • Instant follow        │     │   require approval      │
│ • Discoverable in       │     │ • Limited visibility    │
│   search                │     │   in explore            │
└─────────────────────────┘     └─────────────────────────┘
```

### Technical Terms Explained:

**1. Privacy Enum**
```java
public enum Privacy {
    PUBLIC,
    PRIVATE
}
```
- Stored in `privacy` column of users table
- Default: PUBLIC

**2. Privacy Update**
```java
@PutMapping("/privacy")
public ResponseEntity<ApiResponse<Void>> updatePrivacySettings(
        @RequestHeader("X-User-Id") Long userId,
        @RequestBody Map<String, Object> settings) {
    String privacyVal = (String) settings.getOrDefault("privacy", "PUBLIC");
    user.setPrivacy(Privacy.valueOf(privacyVal.toUpperCase()));
    userRepository.save(user);
}
```
- Accepts "PUBLIC" or "PRIVATE" string
- Converts to enum using `valueOf()`
- Persists to database

**3. Connection Request Flow (Private Account)**
```java
// All follow requests require approval
ConnectionStatus status = ConnectionStatus.PENDING;
Connection connection = Connection.builder()
    .followerId(currentUserId)
    .followingId(userId)
    .status(status)
    .build();
```
- Creates PENDING connection
- Target user must accept/reject
- Notification sent to target user

---

# SLIDE 15: Database Architecture

## MySQL Container Setup

```
┌─────────────────────────────────────────────────────────────────┐
│                    DATABASE ARCHITECTURE                         │
└─────────────────────────────────────────────────────────────────┘

┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│ mysql-user  │  │ mysql-post  │  │ mysql-      │
│ Port: 3307  │  │ Port: 3308  │  │ interaction │
│ user_db     │  │ post_db     │  │ Port: 3309  │
└─────────────┘  └─────────────┘  └─────────────┘

┌─────────────┐  ┌─────────────┐
│ mysql-      │  │ mysql-      │
│ connection  │  │ notification│
│ Port: 3310  │  │ Port: 3311  │
└─────────────┘  └─────────────┘
```

### Technical Terms Explained:

**1. Docker Volumes**
```yaml
volumes:
  - user-db-data:/var/lib/mysql
```
- Persistent storage outside container
- Data survives container restart
- Named volume: `user-db-data`

**2. Database Per Service Pattern**
- Each microservice owns its database
- No direct database sharing
- Communication via APIs only
- Enables independent scaling

**3. JPA Entity Mapping**
```java
@Entity
@Table(name = "users")
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(unique = true, nullable = false)
    private String username;
}
```
- `@Entity`: Marks class as JPA entity
- `@Table`: Specifies database table name
- `@Id`: Primary key
- `@GeneratedValue(IDENTITY)`: Auto-increment

**4. Hibernate DDL Auto**
```yaml
spring.jpa.hibernate.ddl-auto: update
```
- `update`: Creates/modifies tables to match entities
- `create`: Drops and recreates on startup
- `validate`: Only validates, no changes
- `none`: No DDL operations

---

# SLIDE 16: Spring Cloud Config Server

## Centralized Configuration

```
┌─────────────────────────────────────────────────────────────────┐
│                    CONFIG SERVER (Port 8888)                     │
└─────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│ user-service  │    │ post-service  │    │ notification- │
│ .yml          │    │ .yml          │    │ service.yml   │
└───────────────┘    └───────────────┘    └───────────────┘
```

### Technical Terms Explained:

**1. @EnableConfigServer**
- Activates Spring Cloud Config Server
- Serves configuration files to clients
- Supports Git, file system, or vault backends

**2. Config Import**
```yaml
spring.config.import: optional:configserver:http://config-server:8888
```
- `optional`: Don't fail if config server unavailable
- Services fetch config on startup
- Enables centralized property management

**3. Profile-Based Configuration**
- `application.yml`: Default config
- `application-dev.yml`: Development overrides
- `application-prod.yml`: Production overrides
- Activated via `SPRING_PROFILES_ACTIVE`

---

# SLIDE 17: Error Handling & API Response

## Standardized API Response Format

```json
{
    "success": true,
    "message": "Operation completed successfully",
    "data": {
        "id": 1,
        "username": "john_doe"
    }
}
```

### Technical Terms Explained:

**1. Generic ApiResponse Class**
```java
@Getter @Setter @NoArgsConstructor @AllArgsConstructor
public class ApiResponse<T> {
    private boolean success;
    private String message;
    private T data;
    
    public static <T> ApiResponse<T> success(String message, T data) {
        return new ApiResponse<>(true, message, data);
    }
    
    public static <T> ApiResponse<T> error(String message) {
        return new ApiResponse<>(false, message, null);
    }
}
```
- Generic type `<T>` allows any data type
- Factory methods for consistent creation
- Used across all services

**2. ResponseEntity**
```java
return ResponseEntity.ok(ApiResponse.success("Success", data));
return ResponseEntity.status(HttpStatus.CREATED).body(ApiResponse.success("Created", data));
```
- Wraps response with HTTP status code
- `ok()`: 200 OK
- `status(CREATED)`: 201 Created
- `badRequest()`: 400 Bad Request

---

# SLIDE 18: Frontend Architecture

## Angular Component Structure

```
┌─────────────────────────────────────────────────────────────────┐
│                    ANGULAR ARCHITECTURE                          │
└─────────────────────────────────────────────────────────────────┘

src/app/
├── core/
│   ├── services/          # Singleton services
│   │   ├── auth.service.ts
│   │   ├── post.service.ts
│   │   └── analytics.service.ts
│   ├── interceptors/      # HTTP interceptors
│   │   └── auth.interceptor.ts
│   └── guards/            # Route guards
│       └── auth.guard.ts
├── features/
│   ├── feed/              # Feature module
│   ├── profile/
│   ├── analytics/
│   └── settings/
└── shared/
    └── components/        # Reusable components
```

### Technical Terms Explained:

**1. HTTP Interceptor**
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
- Intercepts ALL HTTP requests
- Adds Authorization header automatically
- Excludes auth endpoints (login/register)

**2. Observable & RxJS**
```typescript
this.postService.getPersonalizedFeed(0, 20).subscribe({
    next: (response) => { /* handle success */ },
    error: (err) => { /* handle error */ }
});
```
- Asynchronous data streams
- `subscribe()`: Executes the Observable
- `next`: Success callback
- `error`: Error callback

**3. Change Detection**
```typescript
constructor(private cdr: ChangeDetectorRef) {}

this.cdr.markForCheck();  // Trigger change detection
this.cdr.detectChanges(); // Immediate detection
```
- Angular's mechanism to update DOM
- `OnPush` strategy: Only checks when inputs change
- Manual triggering for async updates

---

# SLIDE 19: Security Best Practices

## Security Implementation Summary

| Security Measure | Implementation | Purpose |
|-----------------|----------------|---------|
| Password Hashing | BCrypt with salt | Protect stored passwords |
| JWT Tokens | HMAC-SHA256 signed | Stateless authentication |
| Token Expiration | Configurable (e.g., 24h) | Limit token validity |
| CORS | Configured origins | Prevent cross-origin attacks |
| Input Validation | Server-side checks | Prevent injection attacks |
| HTTPS | TLS encryption | Secure data in transit |

### Key Security Patterns:

**1. Stateless Authentication**
- No server-side session storage
- Token contains all needed info
- Scales horizontally

**2. Defense in Depth**
- Multiple security layers
- Gateway validates token
- Services verify X-User-Id

**3. Principle of Least Privilege**
- Services only access own database
- API endpoints require authentication
- Role-based access control ready

---

# SLIDE 20: Summary - Technical Stack

## Complete Technical Overview

| Layer | Technology | Key Features |
|-------|------------|--------------|
| **Frontend** | Angular 17+ | Components, Services, RxJS, Interceptors |
| **API Gateway** | Spring Cloud Gateway | Routing, Filters, Load Balancing |
| **Authentication** | JWT + BCrypt | Stateless, Secure password storage |
| **Services** | Spring Boot 3.2 | REST APIs, JPA, Feign Clients |
| **Messaging** | WebSocket + STOMP | Real-time communication |
| **Scheduling** | @Scheduled | Automated post publishing |
| **Discovery** | Netflix Eureka | Service registration & discovery |
| **Configuration** | Spring Cloud Config | Centralized configuration |
| **Database** | MySQL 8.0 | Per-service databases |
| **Containerization** | Docker Compose | Multi-container orchestration |

---

# END OF PRESENTATION

## Key Takeaways:
1. **Microservices** enable independent scaling and deployment
2. **JWT** provides stateless, secure authentication
3. **BCrypt** protects passwords with one-way hashing
4. **WebSocket/STOMP** enables real-time messaging
5. **@Scheduled** automates background tasks
6. **Feign Clients** simplify inter-service communication
7. **Eureka** enables dynamic service discovery
8. **Docker** ensures consistent deployment environments
