from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

PRIMARY = RGBColor(59, 130, 246)
SECONDARY = RGBColor(99, 102, 241)
ACCENT = RGBColor(16, 185, 129)
DARK = RGBColor(30, 41, 59)
WHITE = RGBColor(255, 255, 255)
LIGHT_BG = RGBColor(248, 250, 252)
ORANGE = RGBColor(249, 115, 22)
RED = RGBColor(239, 68, 68)
PURPLE = RGBColor(168, 85, 247)

def add_title_slide(title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = PRIMARY
    bg.line.fill.background()
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12.333), Inches(1.5))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    sb = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(12.333), Inches(1))
    p = sb.text_frame.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(24)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

def add_section_slide(title, color=SECONDARY):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(12.333), Inches(1.5))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

def add_content_slide(title, items, code=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.1))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = PRIMARY
    hdr.line.fill.background()
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12.333), Inches(0.7))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    if code:
        cb = slide.shapes.add_textbox(Inches(0.4), Inches(1.3), Inches(5.8), Inches(5.8))
        tf = cb.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            para.text = f"• {item}"
            para.font.size = Pt(14)
            para.font.color.rgb = DARK
            para.space_after = Pt(6)
        
        codebg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.4), Inches(1.3), Inches(6.5), Inches(5.8))
        codebg.fill.solid()
        codebg.fill.fore_color.rgb = RGBColor(30, 30, 30)
        codetb = slide.shapes.add_textbox(Inches(6.55), Inches(1.45), Inches(6.2), Inches(5.5))
        p = codetb.text_frame.paragraphs[0]
        p.text = code
        p.font.size = Pt(9)
        p.font.name = "Consolas"
        p.font.color.rgb = RGBColor(144, 238, 144)
    else:
        cb = slide.shapes.add_textbox(Inches(0.4), Inches(1.3), Inches(12.5), Inches(5.8))
        tf = cb.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            para.text = f"• {item}"
            para.font.size = Pt(18)
            para.font.color.rgb = DARK
            para.space_after = Pt(10)

def add_def_slide(title, defs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.1))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = ACCENT
    hdr.line.fill.background()
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12.333), Inches(0.7))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    y = 1.25
    for term, defn in defs:
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.4), Inches(y), Inches(12.5), Inches(0.85))
        card.fill.solid()
        card.fill.fore_color.rgb = LIGHT_BG
        ttb = slide.shapes.add_textbox(Inches(0.6), Inches(y + 0.08), Inches(3.5), Inches(0.35))
        p = ttb.text_frame.paragraphs[0]
        p.text = term
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        dtb = slide.shapes.add_textbox(Inches(0.6), Inches(y + 0.42), Inches(12.1), Inches(0.4))
        p = dtb.text_frame.paragraphs[0]
        p.text = defn
        p.font.size = Pt(12)
        p.font.color.rgb = DARK
        y += 0.92

def add_table_slide(title, headers, rows):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.1))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = PRIMARY
    hdr.line.fill.background()
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12.333), Inches(0.7))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    nr = len(rows) + 1
    nc = len(headers)
    tbl = slide.shapes.add_table(nr, nc, Inches(0.4), Inches(1.3), Inches(12.5), Inches(min(0.4*nr, 5.5))).table
    for i, h in enumerate(headers):
        cell = tbl.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        p = cell.text_frame.paragraphs[0]
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.font.size = Pt(11)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = tbl.cell(r + 1, c)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(10)
            p.font.color.rgb = DARK

# ===== SLIDES =====
add_title_slide("RevConnect", "Complete Technical Documentation\nAll Features Explained")

add_content_slide("Table of Contents", [
    "1. Architecture (Microservices, Eureka, Gateway)",
    "2. Authentication (BCrypt, JWT, OTP, Password Reset)",
    "3. User Management (Profiles, Privacy, Block/Report)",
    "4. Posts (Create, Edit, Pin, CTA, Product Tags)",
    "5. Stories (24-hour, Highlights, Archive)",
    "6. Hashtags (Trending, Follow, Search)",
    "7. Media (Upload, Multiple Files, Video)",
    "8. Interactions (Like, Comment, Share, View)",
    "9. Bookmarks (Save Posts)",
    "10. Connections (Follow, Requests, Accept/Reject)",
    "11. Direct Messaging (WebSocket, Real-time)",
    "12. Notifications (Types, Preferences)",
    "13. Analytics (Overview, Demographics)",
    "14. Search (Global, Advanced, Trending)",
    "15. Business (Profiles, Showcase)",
    "16. Admin (User Mgmt, Reports, Stats)",
    "17. Settings (Password, Privacy, Account)",
    "18. Feed & Scheduling (Personalized, Scheduled Posts)",
])

# SECTION 1: ARCHITECTURE
add_section_slide("SECTION 1: Architecture", PRIMARY)

add_table_slide("All Microservices", ["Service", "Port", "Purpose"], [
    ["eureka-server", "8761", "Service Registry & Discovery"],
    ["config-server", "8888", "Centralized Configuration"],
    ["api-gateway", "8080", "Routing, JWT Validation"],
    ["user-service", "8081", "Auth, Users, Settings, Admin"],
    ["post-service", "8082", "Posts, Stories, Hashtags, Media"],
    ["feed-service", "8083", "Personalized Feed"],
    ["interaction-service", "8084", "Likes, Comments, Analytics"],
    ["connection-service", "8085", "Follow/Unfollow"],
    ["notification-service", "8086", "Notifications, DMs"],
])

add_def_slide("Technical Terms: Architecture", [
    ("Microservices", "App built as small independent services communicating via REST"),
    ("Service Discovery", "Services register and find each other dynamically via Eureka"),
    ("API Gateway", "Single entry point routing requests to services"),
    ("Feign Client", "Declarative REST client for inter-service calls"),
    ("Circuit Breaker", "Prevents cascading failures when service is down"),
])

add_content_slide("Eureka Service Discovery", [
    "@EnableEurekaServer activates registry",
    "@EnableDiscoveryClient on each service",
    "Services register: name, IP, port",
    "Heartbeat every 30 seconds",
    "lb://service-name for load-balanced routing",
], code="""@EnableEurekaServer
public class EurekaServerApplication {}

@EnableDiscoveryClient
@EnableFeignClients
public class UserServiceApplication {}

// application.yml
eureka:
  client:
    service-url:
      defaultZone: http://eureka:8761/eureka/""")

add_content_slide("API Gateway Authentication", [
    "GlobalFilter intercepts ALL requests",
    "Extracts JWT from Authorization header",
    "Validates signature with secret key",
    "Extracts userId from claims",
    "Adds X-User-Id header for services",
], code="""@Component
public class AuthenticationFilter 
    implements GlobalFilter {
  
  public Mono<Void> filter(
      ServerWebExchange exchange,
      GatewayFilterChain chain) {
    
    String token = getToken(exchange);
    Claims claims = Jwts.parser()
      .verifyWith(getSigningKey())
      .build()
      .parseSignedClaims(token)
      .getPayload();
    
    request = request.mutate()
      .header("X-User-Id", 
        claims.get("userId").toString())
      .build();
    
    return chain.filter(exchange);
  }
}""")

# SECTION 2: AUTHENTICATION
add_section_slide("SECTION 2: Authentication", SECONDARY)

add_content_slide("BCrypt Password Hashing", [
    "One-way cryptographic hash function",
    "Cannot reverse hash to get password",
    "SALT: Random data prevents rainbow attacks",
    "Cost Factor 10 = 1024 iterations",
    "Format: $2a$10$[salt][hash]",
], code="""@Bean
public PasswordEncoder passwordEncoder() {
  return new BCryptPasswordEncoder();
}

// Register - Hash password
user.setPassword(
  passwordEncoder.encode(password));

// Login - Verify password
if (!passwordEncoder.matches(
    inputPassword, storedHash)) {
  throw new BadCredentialsException();
}

// Hash example:
// $2a$10$N9qo8uLOickgx2ZMRZoMye...""")

add_content_slide("JWT Token Generation", [
    "JWT = JSON Web Token",
    "Structure: HEADER.PAYLOAD.SIGNATURE",
    "Claims: sub, userId, iat, exp",
    "Signed with HMAC-SHA256",
    "Stateless - no server session",
], code="""public String generateToken(User user) {
  return Jwts.builder()
    .subject(user.getUsername())
    .claim("userId", user.getId())
    .issuedAt(new Date())
    .expiration(new Date(
      System.currentTimeMillis() + 
      jwtExpiration))
    .signWith(getSigningKey())
    .compact();
}

public boolean validateToken(String token) {
  Jwts.parser()
    .verifyWith(getSigningKey())
    .build()
    .parseSignedClaims(token);
  return true;
}""")

add_content_slide("Email OTP Verification", [
    "6-digit random OTP generated",
    "Stored with 10-minute expiry",
    "Sent via SMTP email",
    "User enters OTP to verify",
    "Account activated on success",
], code="""private String generateOtp() {
  return String.format("%06d", 
    new Random().nextInt(999999));
}

// Register
user.setVerificationCode(otp);
user.setVerificationCodeExpiry(
  LocalDateTime.now().plusMinutes(10));
emailService.sendVerificationEmail(
  email, otp);

// Verify
if (!user.getVerificationCode()
    .equals(inputOtp))
  throw new RuntimeException("Invalid");
if (expiry.isBefore(LocalDateTime.now()))
  throw new RuntimeException("Expired");
user.setEmailVerified(true);""")

add_content_slide("Password Reset Flow", [
    "User enters email for reset",
    "UUID token generated with expiry",
    "Reset link sent via email",
    "User enters new password",
    "Password hashed and saved",
], code="""public void forgotPassword(String email) {
  String token = UUID.randomUUID().toString();
  user.setVerificationCode(token);
  user.setVerificationCodeExpiry(
    LocalDateTime.now().plusMinutes(30));
  
  String link = frontendUrl + 
    "/reset-password?token=" + token;
  emailService.sendResetEmail(email, link);
}

public void resetPassword(
    String token, String newPassword) {
  User user = userRepository
    .findByVerificationCode(token)
    .orElseThrow();
  
  user.setPassword(
    passwordEncoder.encode(newPassword));
  user.setVerificationCode(null);
  userRepository.save(user);
}""")

# SECTION 3-6: USER, POSTS, STORIES, HASHTAGS
add_section_slide("SECTION 3: User Management", ACCENT)

add_table_slide("User Features", ["Feature", "Endpoint"], [
    ["Get User", "GET /api/users/{userId}"],
    ["Update Profile", "PUT /api/users/me"],
    ["Update Privacy", "PATCH /api/users/me/privacy"],
    ["Block User", "POST /api/users/{userId}/block"],
    ["Report User", "POST /api/users/{userId}/report"],
    ["Suggested Users", "GET /api/users/suggested"],
])

add_section_slide("SECTION 4: Posts", ORANGE)

add_table_slide("Post Features", ["Feature", "Endpoint"], [
    ["Create Post", "POST /api/posts"],
    ["Get Post", "GET /api/posts/{postId}"],
    ["Update Post", "PUT /api/posts/{postId}"],
    ["Delete Post", "DELETE /api/posts/{postId}"],
    ["Pin Post", "PATCH /api/posts/{postId}/pin"],
    ["Set CTA", "POST /api/posts/{postId}/cta"],
    ["Schedule Post", "POST /api/posts/schedule"],
    ["Trending", "GET /api/posts/trending"],
])

add_content_slide("Post Creation", [
    "PostRequest: content, mediaUrls, postType",
    "CTA: ctaLabel, ctaUrl for business",
    "productTags for shoppable posts",
    "scheduledAt for scheduled posts",
    "Hashtags extracted from content",
], code="""@PostMapping
public ResponseEntity<?> createPost(
    @RequestHeader("X-User-Id") Long userId,
    @RequestBody PostRequest request) {
  
  Post post = Post.builder()
    .userId(userId)
    .content(request.getContent())
    .mediaUrls(String.join(",", 
      request.getMediaUrls()))
    .postType(request.getPostType())
    .ctaLabel(request.getCtaLabel())
    .ctaUrl(request.getCtaUrl())
    .isPublished(
      request.getScheduledAt() == null)
    .scheduledAt(request.getScheduledAt())
    .build();
  
  post = postRepository.save(post);
  extractHashtags(post);
  return created(mapToResponse(post));
}""")

add_section_slide("SECTION 5: Stories", PURPLE)

add_table_slide("Story Features", ["Feature", "Endpoint"], [
    ["Create Story", "POST /api/stories"],
    ["Get Feed", "GET /api/stories/feed"],
    ["View Story", "POST /api/stories/{id}/view"],
    ["React", "POST /api/stories/{id}/react"],
    ["Highlights", "GET /api/stories/highlights"],
    ["Archive", "GET /api/stories/archive"],
])

add_content_slide("Stories - 24 Hour Expiry", [
    "expiresAt = now + 24 hours",
    "Query: WHERE expiresAt > NOW()",
    "viewCount incremented on view",
    "isHighlight saves permanently",
    "Archive shows expired stories",
], code="""@PostMapping
public ResponseEntity<?> createStory(
    @RequestHeader("X-User-Id") Long userId,
    @RequestParam String mediaUrl) {
  
  Story story = Story.builder()
    .userId(userId)
    .mediaUrl(mediaUrl)
    .expiresAt(LocalDateTime.now()
      .plusHours(24))
    .build();
  
  return created(storyRepository.save(story));
}

// Get active stories
storyRepository
  .findByExpiresAtAfterOrderByCreatedAtDesc(
    LocalDateTime.now());""")

add_section_slide("SECTION 6: Hashtags", RED)

add_table_slide("Hashtag Features", ["Feature", "Endpoint"], [
    ["Trending", "GET /api/hashtags/trending"],
    ["Posts by Tag", "GET /api/hashtags/{tag}/posts"],
    ["Follow Tag", "POST /api/hashtags/{tag}/follow"],
    ["Search", "GET /api/hashtags/search"],
    ["Autocomplete", "GET /api/hashtags/autocomplete"],
])

# SECTION 7-9: MEDIA, INTERACTIONS, BOOKMARKS
add_section_slide("SECTION 7: Media Upload", PRIMARY)

add_table_slide("Media Features", ["Feature", "Endpoint"], [
    ["Upload File", "POST /api/media/upload"],
    ["Upload Multiple", "POST /api/media/upload/multiple"],
    ["Profile Picture", "POST /api/media/upload/profile-picture"],
    ["Upload Video", "POST /api/media/upload/video"],
    ["Get File", "GET /api/media/files/{fileName}"],
])

add_content_slide("File Upload", [
    "MultipartFile for file uploads",
    "UUID prefix ensures unique names",
    "Files saved to uploads directory",
    "Returns URL to access file",
    "Content-Type from extension",
], code="""@PostMapping(value = "/upload",
  consumes = MULTIPART_FORM_DATA_VALUE)
public ResponseEntity<?> uploadFile(
    @RequestParam("file") MultipartFile file) {
  
  String fileName = UUID.randomUUID() + "_" 
    + file.getOriginalFilename();
  
  Path targetPath = uploadDir.resolve(fileName);
  Files.copy(file.getInputStream(), 
    targetPath, REPLACE_EXISTING);
  
  String url = "/api/media/files/" + fileName;
  return created(Map.of("url", url));
}""")

add_section_slide("SECTION 8: Interactions", SECONDARY)

add_table_slide("Interaction Features", ["Feature", "Endpoint"], [
    ["Like Post", "POST /api/posts/{id}/like"],
    ["Unlike", "DELETE /api/posts/{id}/like"],
    ["Add Comment", "POST /api/posts/{id}/comments"],
    ["Get Comments", "GET /api/posts/{id}/comments"],
    ["Reply", "POST /api/comments/{id}/replies"],
    ["Share Post", "POST /api/posts/{id}/share"],
    ["Record View", "POST /api/posts/{id}/view"],
])

add_content_slide("Like & Comment System", [
    "Like unique per user-post",
    "Notification sent to author",
    "Comments support nested replies",
    "parentCommentId for threading",
    "User info enriched via Feign",
], code="""@PostMapping("/posts/{postId}/like")
public ResponseEntity<?> likePost(
    @PathVariable Long postId,
    @RequestHeader("X-User-Id") Long userId) {
  
  if (likeRepository.existsByUserIdAndPostId(
      userId, postId))
    return ok("Already liked");
  
  likeRepository.save(Like.builder()
    .userId(userId).postId(postId).build());
  
  // Notify author
  notificationClient.createNotification(
    NotificationRequest.builder()
      .userId(authorId)
      .type("LIKE")
      .message("liked your post")
      .build());
  
  return created("Liked");
}""")

add_section_slide("SECTION 9: Bookmarks", ACCENT)

add_content_slide("Bookmark System", [
    "Save posts for later viewing",
    "Unique per user-post",
    "Full post data in response",
    "Paginated retrieval",
], code="""@PostMapping("/posts/{postId}")
public ResponseEntity<?> bookmarkPost(
    @PathVariable Long postId,
    @RequestHeader("X-User-Id") Long userId) {
  
  if (!bookmarkRepository
      .existsByUserIdAndPostId(userId, postId)) {
    bookmarkRepository.save(Bookmark.builder()
      .userId(userId)
      .postId(postId)
      .build());
  }
  return created("Bookmarked");
}""")

# SECTION 10-12: CONNECTIONS, MESSAGING, NOTIFICATIONS
add_section_slide("SECTION 10: Connections", ORANGE)

add_table_slide("Connection Features", ["Feature", "Endpoint"], [
    ["Follow", "POST /api/users/{id}/follow"],
    ["Unfollow", "DELETE /api/users/{id}/follow"],
    ["Followers", "GET /api/users/{id}/followers"],
    ["Following", "GET /api/users/{id}/following"],
    ["Pending", "GET /api/connections/pending"],
    ["Accept", "POST /api/connections/{id}/accept"],
    ["Reject", "DELETE /api/connections/{id}/reject"],
])

add_content_slide("Follow Request System", [
    "All follows create PENDING first",
    "Status: PENDING, ACCEPTED, REJECTED",
    "User must accept to become follower",
    "Notification on request",
], code="""@PostMapping("/api/users/{userId}/follow")
public ResponseEntity<?> followUser(
    @PathVariable Long userId,
    @RequestHeader("X-User-Id") Long currentId) {
  
  Connection conn = connectionRepository.save(
    Connection.builder()
      .followerId(currentId)
      .followingId(userId)
      .status(ConnectionStatus.PENDING)
      .build());
  
  notificationClient.createNotification(
    NotificationRequest.builder()
      .userId(userId)
      .type("CONNECTION_REQUEST")
      .message("sent you a request")
      .build());
  
  return created("Request sent");
}""")

add_section_slide("SECTION 11: Direct Messaging", PURPLE)

add_table_slide("Messaging Features", ["Feature", "Endpoint"], [
    ["Conversations", "GET /api/messages/conversations"],
    ["Get Messages", "GET /api/messages/conversations/{id}"],
    ["Send Message", "POST /api/messages/conversations/{id}"],
    ["Edit Message", "PUT /api/messages/{id}"],
    ["Delete", "DELETE /api/messages/{id}"],
    ["React", "POST /api/messages/{id}/react"],
])

add_content_slide("WebSocket Real-Time Messaging", [
    "WebSocket for bidirectional comms",
    "STOMP protocol over WebSocket",
    "SockJS fallback for old browsers",
    "/queue for point-to-point DMs",
    "SimpMessagingTemplate sends msgs",
], code="""@EnableWebSocketMessageBroker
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

// Send message
messagingTemplate.convertAndSendToUser(
  recipientId.toString(),
  "/queue/messages",
  messageData);""")

add_def_slide("Technical Terms: WebSocket", [
    ("WebSocket", "Full-duplex bidirectional protocol over TCP"),
    ("STOMP", "Simple Text Oriented Messaging Protocol"),
    ("SockJS", "Fallback library for WebSocket compatibility"),
    ("Message Broker", "Routes messages to /topic or /queue"),
    ("SimpMessagingTemplate", "Spring class for sending STOMP messages"),
])

add_section_slide("SECTION 12: Notifications", RED)

add_table_slide("Notification Features", ["Feature", "Endpoint"], [
    ["Get All", "GET /api/notifications"],
    ["Unread", "GET /api/notifications/unread"],
    ["Count", "GET /api/notifications/count"],
    ["Mark Read", "PATCH /api/notifications/{id}/read"],
    ["Mark All Read", "PATCH /api/notifications/read-all"],
    ["Delete", "DELETE /api/notifications/{id}"],
])

add_content_slide("Notification System", [
    "Types: LIKE, COMMENT, FOLLOW, SHARE",
    "User preferences checked before sending",
    "isRead flag for read status",
    "Paginated retrieval",
    "Real-time via WebSocket optional",
], code="""@PostMapping
public ResponseEntity<?> createNotification(
    @RequestBody Notification notification) {
  
  // Check user preferences
  Map<String, Object> prefs = 
    userServiceClient.getNotificationPrefs(
      notification.getUserId()).getData();
  
  boolean allowed = switch (notification.getType()) {
    case LIKE -> !Boolean.FALSE.equals(
      prefs.get("notifyLike"));
    case COMMENT -> !Boolean.FALSE.equals(
      prefs.get("notifyComment"));
    default -> true;
  };
  
  if (!allowed) return ok("Skipped");
  
  return ok(notificationRepository
    .save(notification));
}""")

# SECTION 13-15: ANALYTICS, SEARCH, BUSINESS
add_section_slide("SECTION 13: Analytics", PRIMARY)

add_content_slide("Analytics Data Collection", [
    "Overview: likes, comments, views, followers",
    "Demographics: follower types (Personal/Creator/Business)",
    "Engagement rate calculation",
    "Post performance metrics",
    "Feign calls to aggregate data",
], code="""@GetMapping("/overview")
public ResponseEntity<?> getOverview(
    @RequestHeader("X-User-Id") Long userId) {
  
  List<Long> postIds = getUserPostIds(userId);
  
  long likes = likeRepository
    .countByPostIdIn(postIds);
  long comments = commentRepository
    .countByPostIdIn(postIds);
  long views = postViewRepository
    .countByPostIdIn(postIds);
  
  var stats = connectionServiceClient
    .getConnectionStats(userId).getData();
  long followers = (Long) stats
    .get("followersCount");
  
  return ok(Map.of(
    "totalLikes", likes,
    "totalComments", comments,
    "totalViews", views,
    "totalFollowers", followers));
}""")

add_section_slide("SECTION 14: Search", SECONDARY)

add_table_slide("Search Features", ["Feature", "Endpoint"], [
    ["Global Search", "GET /api/search/all"],
    ["Search Users", "GET /api/search/users"],
    ["Search Posts", "GET /api/search/posts"],
    ["Advanced User", "GET /api/search/users/advanced"],
    ["Advanced Post", "GET /api/search/posts/advanced"],
    ["Suggestions", "GET /api/search/suggestions"],
    ["Trending", "GET /api/search/trending"],
    ["Recent", "GET /api/search/recent"],
])

add_section_slide("SECTION 15: Business Features", ACCENT)

add_table_slide("Business Features", ["Feature", "Endpoint"], [
    ["Create Profile", "POST /api/business/profile"],
    ["Get Profile", "GET /api/business/profile/{userId}"],
    ["Update Profile", "PUT /api/business/profile"],
    ["By Category", "GET /api/business/category/{cat}"],
    ["Analytics", "GET /api/business/analytics"],
    ["Showcase", "GET /api/business/showcase"],
    ["Add Showcase", "POST /api/business/showcase"],
])

# SECTION 16-18: ADMIN, SETTINGS, SCHEDULING
add_section_slide("SECTION 16: Admin Panel", ORANGE)

add_table_slide("Admin Features", ["Feature", "Endpoint"], [
    ["All Users", "GET /api/admin/users"],
    ["Suspend User", "PATCH /api/admin/users/{id}/suspend"],
    ["Delete User", "DELETE /api/admin/users/{id}"],
    ["Verify User", "PATCH /api/admin/users/{id}/verify"],
    ["Get Reports", "GET /api/admin/reports"],
    ["Resolve Report", "PATCH /api/admin/reports/{id}/resolve"],
    ["Platform Stats", "GET /api/admin/stats"],
    ["Audit Logs", "GET /api/admin/audit-logs"],
])

add_section_slide("SECTION 17: Settings", PURPLE)

add_table_slide("Settings Features", ["Feature", "Endpoint"], [
    ["Get Privacy", "GET /api/settings/privacy"],
    ["Update Privacy", "PUT /api/settings/privacy"],
    ["Notifications", "GET /api/settings/notifications"],
    ["Update Notifs", "PUT /api/settings/notifications"],
    ["Change Password", "POST /api/settings/password/change"],
    ["Deactivate", "POST /api/settings/account/deactivate"],
    ["Delete Account", "DELETE /api/settings/account"],
    ["External Links", "GET /api/settings/account/external-links"],
])

add_content_slide("Password Change & Account Management", [
    "Verify current password with BCrypt",
    "Hash new password before saving",
    "Deactivate: sets emailVerified=false",
    "Delete: permanent removal (requires password)",
    "Privacy: PUBLIC or PRIVATE enum",
], code="""@PostMapping("/password/change")
public ResponseEntity<?> changePassword(
    @RequestHeader("X-User-Id") Long userId,
    @RequestParam String currentPassword,
    @RequestParam String newPassword) {
  
  User user = userRepository.findById(userId)
    .orElseThrow();
  
  if (!passwordEncoder.matches(
      currentPassword, user.getPassword()))
    return error("Incorrect password");
  
  user.setPassword(
    passwordEncoder.encode(newPassword));
  userRepository.save(user);
  
  return ok("Password changed");
}

@DeleteMapping("/account")
public ResponseEntity<?> deleteAccount(
    @RequestHeader("X-User-Id") Long userId,
    @RequestParam String password) {
  
  if (!passwordEncoder.matches(
      password, user.getPassword()))
    return error("Incorrect password");
  
  userRepository.delete(user);
  return ok("Account deleted");
}""")

add_section_slide("SECTION 18: Feed & Scheduling", RED)

add_content_slide("Personalized Feed", [
    "Get IDs of users being followed",
    "Add own userId to list",
    "Fetch posts from all these users",
    "Sort by createdAt descending",
    "Paginated response",
], code="""@GetMapping("/personalized")
public ResponseEntity<?> getPersonalizedFeed(
    @RequestHeader("X-User-Id") Long userId,
    Pageable pageable) {
  
  // Get following IDs
  List<Long> followingIds = 
    connectionServiceClient
      .getFollowingIds(userId);
  
  // Include own posts
  List<Long> idsToFetch = 
    new ArrayList<>(followingIds);
  idsToFetch.add(userId);
  
  // Fetch posts
  return ok(postServiceClient
    .getFeedPosts(idsToFetch, pageable));
}""")

add_content_slide("Post Scheduling - @Scheduled", [
    "@Scheduled runs task periodically",
    "fixedRate = 15000 (every 15 seconds)",
    "Finds posts: isPublished=false AND scheduledAt<=now",
    "Sets isPublished=true",
    "@Transactional ensures atomicity",
], code="""@Component
@EnableScheduling
public class PostScheduler {
  
  @Scheduled(fixedRate = 15000) // 15 sec
  @Transactional
  public void publishScheduledPosts() {
    List<Post> readyPosts = postRepository
      .findScheduledPostsReady(
        LocalDateTime.now());
    
    for (Post post : readyPosts) {
      post.setIsPublished(true);
      postRepository.save(post);
      log.info("Published: {}", post.getId());
    }
  }
}

// Repository Query (JPQL)
@Query("SELECT p FROM Post p " +
  "WHERE p.isPublished = false " +
  "AND p.scheduledAt <= :now")
List<Post> findScheduledPostsReady(
  @Param("now") LocalDateTime now);""")

add_def_slide("Technical Terms: Scheduling", [
    ("@Scheduled", "Spring annotation for periodic task execution"),
    ("fixedRate", "Execute every N milliseconds"),
    ("@Transactional", "Ensures atomic database operations"),
    ("JPQL", "Java Persistence Query Language for JPA"),
    ("LocalDateTime", "Java date-time without timezone"),
])

# SUMMARY
add_section_slide("SUMMARY", PRIMARY)

add_table_slide("Complete Technical Stack", ["Layer", "Technology", "Key Terms"], [
    ["Auth", "BCrypt + JWT", "Hashing, Salt, HMAC-SHA256, Claims"],
    ["Gateway", "Spring Cloud Gateway", "GlobalFilter, Predicates"],
    ["Discovery", "Netflix Eureka", "Service Registry, Heartbeat"],
    ["Messaging", "WebSocket + STOMP", "Full-duplex, Message Broker"],
    ["Scheduling", "@Scheduled", "fixedRate, Polling"],
    ["Database", "MySQL + JPA", "Entity, Repository, JPQL"],
    ["Frontend", "Angular + RxJS", "Observable, Interceptor"],
    ["Container", "Docker Compose", "Volume, Network"],
])

add_title_slide("Thank You!", "RevConnect - Complete Technical Documentation\nAll Features Explained")

prs.save('d:/Microservices/docs/RevConnect_Complete_Technical_PPT.pptx')
print("PPT created: RevConnect_Complete_Technical_PPT.pptx")
print(f"Total slides: {len(prs.slides)}")
