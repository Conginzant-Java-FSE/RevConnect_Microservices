from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import nsmap

# Helper to create RGB color
def RgbColor(r, g, b):
    from pptx.dml.color import RGBColor
    return RGBColor(r, g, b)

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color scheme
PRIMARY = RgbColor(59, 130, 246)      # Blue
SECONDARY = RgbColor(99, 102, 241)    # Indigo
ACCENT = RgbColor(16, 185, 129)       # Green
DARK = RgbColor(30, 41, 59)           # Dark slate
WHITE = RgbColor(255, 255, 255)
LIGHT_BG = RgbColor(248, 250, 252)

def add_title_slide(title, subtitle):
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)
    
    # Background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = PRIMARY
    bg.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12.333), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(12.333), Inches(1))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(28)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

def add_section_slide(title):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = SECONDARY
    bg.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(12.333), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

def add_content_slide(title, content_items, has_code=False, code_text=""):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Header bar
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2))
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY
    header.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.333), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Content
    if has_code:
        # Split layout: content left, code right
        content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(5.5), Inches(5.5))
        tf = content_box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(content_items):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(18)
            p.font.color.rgb = DARK
            p.space_after = Pt(12)
        
        # Code box
        code_bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.2), Inches(1.5), Inches(6.8), Inches(5.5))
        code_bg.fill.solid()
        code_bg.fill.fore_color.rgb = RgbColor(30, 30, 30)
        
        code_box = slide.shapes.add_textbox(Inches(6.4), Inches(1.7), Inches(6.4), Inches(5.1))
        tf = code_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = code_text
        p.font.size = Pt(11)
        p.font.name = "Consolas"
        p.font.color.rgb = RgbColor(144, 238, 144)
    else:
        content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
        tf = content_box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(content_items):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(22)
            p.font.color.rgb = DARK
            p.space_after = Pt(16)

def add_diagram_slide(title, boxes, arrows_desc):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Header
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2))
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY
    header.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.333), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Draw boxes
    colors = [PRIMARY, SECONDARY, ACCENT, RgbColor(239, 68, 68), RgbColor(245, 158, 11)]
    for i, (box_text, x, y, w, h) in enumerate(boxes):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        shape.fill.solid()
        shape.fill.fore_color.rgb = colors[i % len(colors)]
        
        tf = shape.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = box_text
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
        tf.anchor = MSO_ANCHOR.MIDDLE
    
    # Arrow description
    if arrows_desc:
        desc_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.8), Inches(12.333), Inches(1.2))
        tf = desc_box.text_frame
        p = tf.paragraphs[0]
        p.text = arrows_desc
        p.font.size = Pt(16)
        p.font.color.rgb = DARK
        p.alignment = PP_ALIGN.CENTER

def add_table_slide(title, headers, rows):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Header
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2))
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY
    header.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.333), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Table
    num_rows = len(rows) + 1
    num_cols = len(headers)
    table = slide.shapes.add_table(num_rows, num_cols, Inches(0.5), Inches(1.5), Inches(12.333), Inches(0.5 * num_rows)).table
    
    # Header row
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        p = cell.text_frame.paragraphs[0]
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.font.size = Pt(14)
    
    # Data rows
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = table.cell(r + 1, c)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(12)
            p.font.color.rgb = DARK

def add_definition_slide(title, definitions):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Header
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2))
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY
    header.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.333), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Definitions in cards
    y_pos = 1.5
    for term, definition in definitions:
        # Card background
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(y_pos), Inches(12.333), Inches(0.9))
        card.fill.solid()
        card.fill.fore_color.rgb = LIGHT_BG
        
        # Term
        term_box = slide.shapes.add_textbox(Inches(0.7), Inches(y_pos + 0.1), Inches(3), Inches(0.4))
        tf = term_box.text_frame
        p = tf.paragraphs[0]
        p.text = term
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        
        # Definition
        def_box = slide.shapes.add_textbox(Inches(0.7), Inches(y_pos + 0.45), Inches(11.8), Inches(0.4))
        tf = def_box.text_frame
        p = tf.paragraphs[0]
        p.text = definition
        p.font.size = Pt(14)
        p.font.color.rgb = DARK
        
        y_pos += 1.0

# ============== CREATE SLIDES ==============

# Slide 1: Title
add_title_slide("RevConnect", "Social Media Platform - Technical Documentation\nMicroservices Architecture with Spring Boot & Angular")

# Slide 2: Section - Architecture
add_section_slide("SECTION 1: Architecture Overview")

# Slide 3: Microservices Table
add_table_slide(
    "Microservices Architecture",
    ["Service", "Port", "Purpose"],
    [
        ["user-service", "8081", "User accounts, authentication, profiles, settings"],
        ["post-service", "8082", "Posts, stories, media uploads, scheduling"],
        ["feed-service", "8083", "Personalized feed generation"],
        ["interaction-service", "8084", "Likes, comments, shares, analytics"],
        ["connection-service", "8085", "Follow/unfollow, friend requests"],
        ["notification-service", "8086", "Notifications, direct messages (WebSocket)"],
        ["api-gateway", "8080", "Single entry point, request routing"],
        ["eureka-server", "8761", "Service discovery & registration"],
        ["config-server", "8888", "Centralized configuration management"],
    ]
)

# Slide 4: Service Discovery Diagram
add_diagram_slide(
    "Service Discovery with Netflix Eureka",
    [
        ("EUREKA SERVER\n(Port 8761)\nService Registry", 4.5, 1.5, 4, 1.2),
        ("user-service\n8081", 0.5, 3.5, 2.5, 1),
        ("post-service\n8082", 3.5, 3.5, 2.5, 1),
        ("feed-service\n8083", 6.5, 3.5, 2.5, 1),
        ("notification-service\n8086", 9.5, 3.5, 2.5, 1),
    ],
    "Flow: Services register on startup → Send heartbeat every 30 seconds → Query Eureka to find other services"
)

# Slide 5: Technical Terms - Service Discovery
add_definition_slide(
    "Technical Terms: Service Discovery",
    [
        ("@EnableEurekaServer", "Annotation that activates Netflix Eureka Server - creates a service registry"),
        ("@EnableDiscoveryClient", "Annotation on each microservice to register with Eureka on startup"),
        ("Service Registry", "Central database storing service name, IP address, port, and health status"),
        ("Heartbeat", "Periodic signal (every 30 seconds) confirming service is alive"),
        ("Load Balancing", "Distributes requests evenly across multiple service instances"),
    ]
)

# Slide 6: API Gateway Diagram
add_diagram_slide(
    "API Gateway - Single Entry Point",
    [
        ("CLIENT\n(Angular App)", 0.5, 2.5, 2, 1.5),
        ("API GATEWAY\n(Port 8080)\nRouting + Auth", 4, 2.5, 3, 1.5),
        ("/api/users → user-service", 8.5, 1.5, 4, 0.8),
        ("/api/posts → post-service", 8.5, 2.5, 4, 0.8),
        ("/api/messages → notification", 8.5, 3.5, 4, 0.8),
    ],
    "Gateway validates JWT token → Extracts userId → Adds X-User-Id header → Routes to correct service"
)

# Slide 7: Technical Terms - API Gateway
add_definition_slide(
    "Technical Terms: API Gateway",
    [
        ("GlobalFilter", "Spring interface that intercepts ALL requests passing through the gateway"),
        ("Route Predicate", "Condition determining which service handles a request (e.g., Path=/api/posts/**)"),
        ("lb://service-name", "Load-balanced URI - looks up service address in Eureka"),
        ("Circuit Breaker", "Prevents cascading failures - returns fallback when service is down"),
        ("Header Propagation", "Adding X-User-Id header so downstream services know the authenticated user"),
    ]
)

# Slide 8: Section - Authentication
add_section_slide("SECTION 2: Authentication & Security")

# Slide 9: BCrypt Password Hashing
add_content_slide(
    "BCrypt Password Hashing",
    [
        "BCrypt is a ONE-WAY cryptographic hash function",
        "Cannot reverse the hash to get original password",
        "SALT: Random data added before hashing (prevents rainbow table attacks)",
        "COST FACTOR: 10 = 2^10 = 1024 hashing iterations",
        "Intentionally SLOW to prevent brute-force attacks",
        "Input: 'mypassword123'",
        "Output: '$2a$10$N9qo8uLOickgx2ZMRZoMye...'",
    ],
    has_code=True,
    code_text="""// Configuration
@Bean
public PasswordEncoder passwordEncoder() {
    return new BCryptPasswordEncoder();
}

// Registration - Hash password
String hashed = passwordEncoder.encode(
    request.getPassword()
);
user.setPassword(hashed);

// Login - Verify password
boolean valid = passwordEncoder.matches(
    inputPassword, 
    storedHash
);
// Returns true if password matches"""
)

# Slide 10: JWT Token Structure
add_content_slide(
    "JWT (JSON Web Token) Authentication",
    [
        "JWT is a compact, URL-safe token for secure information transmission",
        "STATELESS: Server doesn't store session data",
        "Structure: HEADER.PAYLOAD.SIGNATURE",
        "HEADER: Algorithm (HS256) and token type (JWT)",
        "PAYLOAD: Claims - sub (username), userId, iat (issued at), exp (expiry)",
        "SIGNATURE: HMAC-SHA256 hash of header + payload + secret key",
        "Only server with secret key can create/verify tokens",
    ],
    has_code=True,
    code_text="""// Generate Token
return Jwts.builder()
    .subject(user.getUsername())  // sub
    .claim("userId", user.getId())
    .issuedAt(new Date())         // iat
    .expiration(expiryDate)       // exp
    .signWith(getSigningKey())    // HMAC-SHA256
    .compact();

// Validate Token
Claims claims = Jwts.parser()
    .verifyWith(getSigningKey())
    .build()
    .parseSignedClaims(token)
    .getPayload();

Long userId = claims.get("userId", Long.class);"""
)

# Slide 11: Technical Terms - Authentication
add_definition_slide(
    "Technical Terms: Authentication",
    [
        ("HMAC-SHA256", "Hash-based Message Authentication Code using SHA-256 algorithm"),
        ("Claims", "Data stored in JWT payload (sub, userId, iat, exp are standard claims)"),
        ("Secret Key", "Only server knows this key - used to sign and verify tokens"),
        ("Stateless Auth", "Server doesn't store sessions; token contains all needed info"),
        ("Bearer Token", "Authorization header format: 'Bearer eyJhbGciOiJIUzI1...'"),
    ]
)

# Slide 12: Email OTP Verification
add_content_slide(
    "Email Verification with OTP",
    [
        "OTP = One-Time Password (6-digit random number)",
        "Generated on registration using Random().nextInt(999999)",
        "Stored in database with 10-minute expiry",
        "Sent via SMTP (Simple Mail Transfer Protocol)",
        "User enters OTP to verify email",
        "Account activated only after verification",
        "Prevents fake email registrations",
    ],
    has_code=True,
    code_text="""// Generate 6-digit OTP
private String generateOtp() {
    return String.format("%06d", 
        new Random().nextInt(999999));
}

// Store with expiry
user.setVerificationCode(otp);
user.setVerificationCodeExpiry(
    LocalDateTime.now().plusMinutes(10)
);

// Send via email
emailService.sendVerificationEmail(
    user.getEmail(), otp
);

// Verify OTP
if (!user.getVerificationCode().equals(inputOtp))
    throw new RuntimeException("Invalid OTP");
if (expiry.isBefore(LocalDateTime.now()))
    throw new RuntimeException("OTP expired");"""
)

# Slide 13: Section - Features
add_section_slide("SECTION 3: Core Features")

# Slide 14: Post Scheduling
add_content_slide(
    "Post Scheduling Feature",
    [
        "User selects date/time for post to be published",
        "Post saved with is_published = false",
        "@Scheduled annotation runs task every 15 seconds",
        "Checks: WHERE is_published=false AND scheduled_at <= NOW()",
        "Sets is_published = true for matching posts",
        "@Transactional ensures atomic database operations",
        "LocalDateTime used for timestamp comparison",
    ],
    has_code=True,
    code_text="""@Component
@EnableScheduling
public class PostScheduler {

    @Scheduled(fixedRate = 15000) // 15 sec
    @Transactional
    public void publishScheduledPosts() {
        List<Post> ready = postRepository
            .findScheduledPostsReady(
                LocalDateTime.now()
            );
        
        for (Post post : ready) {
            post.setIsPublished(true);
            postRepository.save(post);
            log.info("Published post: {}", 
                post.getId());
        }
    }
}

// Repository Query (JPQL)
@Query("SELECT p FROM Post p " +
       "WHERE p.isPublished = false " +
       "AND p.scheduledAt <= :now")
List<Post> findScheduledPostsReady(
    @Param("now") LocalDateTime now);"""
)

# Slide 15: Technical Terms - Scheduling
add_definition_slide(
    "Technical Terms: Post Scheduling",
    [
        ("@Scheduled", "Spring annotation for periodic task execution"),
        ("fixedRate", "Execute every N milliseconds regardless of previous execution time"),
        ("@Transactional", "Ensures all database operations commit together or rollback on error"),
        ("LocalDateTime", "Java 8+ date-time without timezone (e.g., 2024-03-18T15:30:00)"),
        ("JPQL", "Java Persistence Query Language - object-oriented SQL for JPA entities"),
    ]
)

# Slide 16: WebSocket Messaging
add_diagram_slide(
    "Direct Messaging with WebSocket",
    [
        ("User A\nBrowser", 0.5, 2.5, 2, 1.5),
        ("WebSocket Server\n(STOMP Protocol)\nMessage Broker", 4.5, 2.5, 4, 1.5),
        ("User B\nBrowser", 10, 2.5, 2, 1.5),
    ],
    "Full-duplex communication: Both sides can send messages anytime over persistent connection"
)

# Slide 17: WebSocket Code
add_content_slide(
    "WebSocket Configuration & Messaging",
    [
        "WebSocket = Full-duplex, bidirectional communication",
        "STOMP = Simple Text Oriented Messaging Protocol",
        "SockJS = Fallback for browsers without WebSocket",
        "/topic = Broadcast to all subscribers (one-to-many)",
        "/queue = Point-to-point messaging (one-to-one)",
        "SimpMessagingTemplate sends messages to users",
        "Messages saved to DB + sent via WebSocket",
    ],
    has_code=True,
    code_text="""@Configuration
@EnableWebSocketMessageBroker
public class WebSocketConfig {
    
    public void configureMessageBroker(
            MessageBrokerRegistry config) {
        config.enableSimpleBroker(
            "/topic", "/queue");
        config.setUserDestinationPrefix("/user");
    }
    
    public void registerStompEndpoints(
            StompEndpointRegistry registry) {
        registry.addEndpoint("/ws")
            .withSockJS();
    }
}

// Send real-time message
messagingTemplate.convertAndSendToUser(
    recipientId.toString(),
    "/queue/messages",
    messageData
);"""
)

# Slide 18: Technical Terms - WebSocket
add_definition_slide(
    "Technical Terms: Direct Messaging",
    [
        ("WebSocket", "Protocol for real-time, bidirectional communication over single TCP connection"),
        ("STOMP", "Simple Text Oriented Messaging Protocol - defines message format over WebSocket"),
        ("SockJS", "JavaScript library providing WebSocket-like API with fallbacks (XHR polling)"),
        ("Message Broker", "Routes messages to correct subscribers (/topic for broadcast, /queue for P2P)"),
        ("SimpMessagingTemplate", "Spring's abstraction for sending STOMP messages to users"),
    ]
)

# Slide 19: Section - Analytics
add_section_slide("SECTION 4: Analytics Dashboard")

# Slide 20: Analytics Collection
add_content_slide(
    "Analytics Data Collection",
    [
        "User actions (like, comment, share, view) saved to interaction_db",
        "Analytics endpoint aggregates data using COUNT queries",
        "Feign Client calls other services for data (followers, posts)",
        "Engagement Rate = (Likes + Comments + Shares) / Posts",
        "Audience Demographics: Categorize followers by userType",
        "Data returned as JSON to frontend",
        "Frontend renders using CSS progress bars",
    ],
    has_code=True,
    code_text="""@GetMapping("/overview")
public ResponseEntity<?> getOverview(
        @RequestHeader("X-User-Id") Long userId) {
    
    // Get user's post IDs
    List<Long> postIds = getUserPostIds(userId);
    
    // Aggregate interactions (COUNT queries)
    long likes = likeRepository
        .countByPostIdIn(postIds);
    long comments = commentRepository
        .countByPostIdIn(postIds);
    long views = postViewRepository
        .countByPostIdIn(postIds);
    
    // Get followers from connection-service
    var stats = connectionServiceClient
        .getConnectionStats(userId);
    long followers = stats.getData()
        .get("followersCount");
    
    return ResponseEntity.ok(Map.of(
        "totalLikes", likes,
        "totalComments", comments,
        "totalViews", views,
        "totalFollowers", followers
    ));
}"""
)

# Slide 21: Technical Terms - Analytics
add_definition_slide(
    "Technical Terms: Analytics",
    [
        ("Repository Aggregation", "Spring Data JPA derives COUNT/SUM queries from method names"),
        ("Feign Client", "Declarative REST client - interface-based HTTP calls between services"),
        ("@FeignClient", "Annotation declaring a Feign client with service name for Eureka lookup"),
        ("forkJoin (RxJS)", "Angular operator executing multiple API calls in parallel"),
        ("CSS Progress Bars", "[style.width.%] binding for dynamic chart rendering without libraries"),
    ]
)

# Slide 22: Section - Settings
add_section_slide("SECTION 5: Settings & Account Management")

# Slide 23: Password Change
add_content_slide(
    "Password Change Flow",
    [
        "User enters current password + new password",
        "Server verifies current password using BCrypt.matches()",
        "Validates new password (minimum 6 characters)",
        "Hashes new password with BCrypt.encode()",
        "Saves updated password to database",
        "Returns success/error response",
    ],
    has_code=True,
    code_text="""@PostMapping("/password/change")
public ResponseEntity<?> changePassword(
        @RequestHeader("X-User-Id") Long userId,
        @RequestParam String currentPassword,
        @RequestParam String newPassword) {
    
    User user = userRepository.findById(userId)
        .orElseThrow();
    
    // Verify current password
    if (!passwordEncoder.matches(
            currentPassword, user.getPassword())) {
        return error("Current password incorrect");
    }
    
    // Validate new password
    if (newPassword.length() < 6) {
        return error("Min 6 characters required");
    }
    
    // Hash and save new password
    user.setPassword(
        passwordEncoder.encode(newPassword)
    );
    userRepository.save(user);
    
    return success("Password changed");
}"""
)

# Slide 24: Account Management Table
add_table_slide(
    "Account Management: Deactivate vs Delete",
    ["Action", "Deactivate", "Delete"],
    [
        ["Type", "Soft disable", "Permanent removal"],
        ["Data", "Preserved in database", "Deleted from database"],
        ["Reversible?", "Yes - login to reactivate", "No - irreversible"],
        ["Implementation", "Set emailVerified = false", "userRepository.delete(user)"],
        ["Requires Password?", "No", "Yes - for confirmation"],
    ]
)

# Slide 25: Privacy Settings
add_content_slide(
    "Privacy Settings: Public vs Private",
    [
        "PUBLIC: Anyone can view profile and posts",
        "PUBLIC: Instant follow (no approval needed)",
        "PUBLIC: Discoverable in search and explore",
        "PRIVATE: Only followers can view content",
        "PRIVATE: Follow requests require approval (PENDING status)",
        "PRIVATE: Limited visibility in explore",
        "Stored as Enum in database (PUBLIC/PRIVATE)",
    ],
    has_code=True,
    code_text="""// Privacy Enum
public enum Privacy {
    PUBLIC,
    PRIVATE
}

// Update Privacy Setting
@PutMapping("/privacy")
public ResponseEntity<?> updatePrivacy(
        @RequestHeader("X-User-Id") Long userId,
        @RequestBody Map<String, Object> settings) {
    
    User user = userRepository.findById(userId)
        .orElseThrow();
    
    String privacyVal = (String) settings
        .get("privacy");
    
    user.setPrivacy(
        Privacy.valueOf(privacyVal.toUpperCase())
    );
    userRepository.save(user);
    
    return success("Privacy updated");
}

// Follow Request (Private Account)
Connection conn = Connection.builder()
    .followerId(currentUserId)
    .followingId(userId)
    .status(ConnectionStatus.PENDING)
    .build();"""
)

# Slide 26: Section - Database
add_section_slide("SECTION 6: Database & Infrastructure")

# Slide 27: Database Architecture
add_table_slide(
    "Database Per Service Pattern",
    ["Container", "Port", "Database", "Service"],
    [
        ["mysql-user", "3307", "user_db", "user-service"],
        ["mysql-post", "3308", "post_db", "post-service"],
        ["mysql-interaction", "3309", "interaction_db", "interaction-service"],
        ["mysql-connection", "3310", "connection_db", "connection-service"],
        ["mysql-notification", "3311", "notification_db", "notification-service"],
    ]
)

# Slide 28: Technical Terms - Database
add_definition_slide(
    "Technical Terms: Database & JPA",
    [
        ("Docker Volume", "Persistent storage outside container - data survives container restart"),
        ("JPA (Java Persistence API)", "ORM specification for mapping Java objects to database tables"),
        ("Hibernate", "JPA implementation - handles SQL generation and object mapping"),
        ("@Entity", "Annotation marking a class as a database table"),
        ("@GeneratedValue(IDENTITY)", "Auto-increment primary key generation strategy"),
    ]
)

# Slide 29: Frontend Architecture
add_content_slide(
    "Frontend Architecture (Angular)",
    [
        "Angular 17+ with standalone components",
        "TypeScript for type-safe JavaScript",
        "RxJS for reactive programming (Observables)",
        "HTTP Interceptor adds JWT to all requests",
        "Route Guards protect authenticated routes",
        "Services handle API calls (singleton pattern)",
        "ChangeDetectorRef for manual UI updates",
    ],
    has_code=True,
    code_text="""// HTTP Interceptor - Adds JWT
export const authInterceptor: 
    HttpInterceptorFn = (req, next) => {
    
    const token = localStorage.getItem('token');
    
    if (token && !req.url.includes('/auth/')) {
        req = req.clone({
            setHeaders: { 
                Authorization: `Bearer ${token}` 
            }
        });
    }
    
    return next(req);
};

// Service - API Call
getPersonalizedFeed(page: number, size: number) {
    return this.http.get<ApiResponse<Page>>(
        `${this.apiUrl}/feed/personalized`,
        { params: { page, size } }
    );
}

// Component - Subscribe to Observable
this.postService.getPersonalizedFeed(0, 20)
    .subscribe({
        next: (res) => this.posts = res.data,
        error: (err) => console.error(err)
    });"""
)

# Slide 30: Summary Table
add_table_slide(
    "Complete Technical Stack Summary",
    ["Layer", "Technology", "Key Technical Terms"],
    [
        ["Authentication", "BCrypt + JWT", "Hashing, Salt, HMAC-SHA256, Claims"],
        ["Gateway", "Spring Cloud Gateway", "GlobalFilter, Predicates, Circuit Breaker"],
        ["Discovery", "Netflix Eureka", "Service Registry, Heartbeat, Load Balancing"],
        ["Messaging", "WebSocket + STOMP", "Full-duplex, Message Broker, SockJS"],
        ["Scheduling", "@Scheduled", "fixedRate, Polling, @Transactional"],
        ["Database", "MySQL + JPA", "Entity, Repository, JPQL, Hibernate"],
        ["Frontend", "Angular + RxJS", "Observable, Interceptor, ChangeDetector"],
        ["Container", "Docker Compose", "Volume, Network, Multi-container"],
    ]
)

# Slide 31: Thank You
add_title_slide("Thank You!", "RevConnect - Technical Documentation\nQuestions?")

# Save
prs.save('d:/Microservices/docs/RevConnect_Technical_Presentation.pptx')
print("PowerPoint created successfully: RevConnect_Technical_Presentation.pptx")
