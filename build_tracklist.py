# -*- coding: utf-8 -*-
"""Sinh folder tracklist từ tracklist-kien-thuc.html và phần đi sâu."""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "tracklist" / "_nguon-mot-file.html"
OUT = ROOT / "tracklist"

FOLDERS = {
    "duc": "lo-trinh-duc",
    "en": "tieng-anh",
    "dsa": "dsa",
    "java": "java",
    "db": "database",
    "devops": "devops",
    "pattern": "micro-design",
    "ai": "ai",
    "de": "data-engineer",
    "pm": "quan-tri-du-an",
}

DEEP = {}


def D(sid, title, *blocks):
    DEEP[(sid, title)] = blocks


D("duc", "Việc làm và tiền",
  ("Lương và thưởng", [
      "Ngày lương là ngày 15",
      "Biết thưởng Tết là chính sách công ty, không phải khoản luật bắt buộc",
      "Đã hỏi hoặc đã đọc quy định thưởng của công ty về việc nghỉ quanh Tết",
      "Không nộp đơn nghỉ khi thưởng chưa vào tài khoản",
  ]),
  ("Hợp đồng", [
      "Hợp đồng xác định thời hạn 3 năm, báo trước 30 ngày theo Điều 35 Bộ luật Lao động 2019",
      "Đã tính ngày làm cuối nếu nghỉ quanh 21/01 hoặc 01/02/2028",
      "Không ký cam kết đào tạo kéo qua đầu năm 2028",
      "Sau 01/04/2027 chỉ đổi việc nếu bị cho nghỉ, trừ khi đã có offer ký và không có tháng trống lương",
  ]),
  ("Tiền sang Đức", [
      "Mỗi tháng để ra 15 triệu",
      "Mốc khoảng 85 triệu vào 15/02/2027",
      "Mốc khoảng 250 triệu vào 15/01/2028",
      "Tài khoản phong tỏa nhận đủ một năm, khoảng 11.904 euro theo mức của năm nộp",
      "Phần nhà hỗ trợ khoảng 200 triệu chỉ vào lúc mở tài khoản, phần còn lại là tiền của mình",
  ]))

D("duc", "Tiếng Anh, APS, GRE",
  ("IELTS", [
      "Bài tháng 3/2027 là bài chẩn đoán, mục tiêu overall 5.0, xem Speaking",
      "Bài chính thức nửa đầu tháng 9/2027, mục tiêu overall 7.0",
      "Biết không ghép điểm của hai bài full",
      "One Skill Retake chỉ khi thiếu một kỹ năng, bài trên máy, trong 60 ngày",
  ]),
  ("APS", [
      "Từ 01/04/2027 ôn môn trên bảng điểm, không ôn theo việc đang làm",
      "Giải thích được môn đó bằng tiếng Anh",
      "Biết APS Việt Nam gồm kiểm tra hồ sơ, phỏng vấn khoảng 15 phút, và bài viết ngắn",
      "Biết DigZert dùng cho nhiều trường, chữ ký số khoảng 3 năm",
      "Với THWS, APS phủ cả bằng thì không cần Master VPD của uni-assist",
  ]),
  ("GRE và tín chỉ", [
      "GRE sau khi APS xong",
      "Một lần ngồi: V từ 155, Q từ 165, AWA từ 3.5, không bù giữa các phần",
      "Thi tại trung tâm, mã trường 2249, mã ngành 0402",
      "Điểm còn hạn khoảng 5 năm, hạn nộp điểm mùa hè là 20/02/2028",
      "Tự đếm khoảng 60 ECTS lõi và không nộp phiếu tự đánh giá",
      "Xin đề cương Toán, Ngôn ngữ hình thức và Ôtômat, Modeling và Semantics",
  ]))

D("duc", "Hồ sơ mùa hè 2028",
  ("THWS", [
      "Chỉ có intake mùa hè",
      "Form đúng phiên bản học kỳ, điền trên máy, không đổi bố cục",
      "Toán từ 20 tín chỉ và Khoa học máy tính từ 15 tín chỉ, chép theo tên học phần và thang điểm của trường",
      "Có tên luận văn, tóm tắt ngắn, link PDF và GitHub phần code của mình",
      "Nộp học bạ và bằng tốt nghiệp phổ thông",
      "Phí 50 euro với người ngoài EU",
      "Giấy tờ chỉ có tiếng Việt thì kèm bản dịch công chứng",
  ]),
  ("TU Darmstadt", [
      "Cổng khoảng 01/12/2027 đến 15/01/2028",
      "Bản photo là bản sao thường, không cần công chứng bản sao",
      "Giấy Việt cần bản gốc kèm bản dịch công chứng",
      "Một chương trình khoa học máy tính dạy bằng tiếng Anh mỗi đợt",
      "Nếu TUCaN tạo tờ bìa thì tờ đó phải tới trước 15/01/2028",
      "Không gửi email xin duyệt trước đề cương",
  ]),
  ("Trường thêm và visa", [
      "RPTU: IELTS 6.5, bản dịch xong trong tháng 10/2027 vì hạn visa 31/10/2027",
      "Potsdam/HPI chỉ nộp khi bảng điểm khớp các rổ thuật toán, lập trình, toán, hệ thống",
      "Xin visa bằng giấy THWS trong tháng 1/2028",
      "Nếu đỗ Darmstadt và chọn trường đó, dùng visa đã có rồi đổi trường sau khi tới",
  ]))

D("en", "Mỗi ngày",
  ("Từ và dạng bài", [
      "Có một danh sách từ đang học, không mở file rồi đóng",
      "Ôn lại từ của các ngày trước, không chỉ học từ mới",
      "Mỗi ngày một path trong giáo trình",
      "Mỗi ngày một dạng câu hỏi, nói được dạng đó hỏi gì",
  ]),
  ("Khung giờ", [
      "Có giờ sáng sớm cố định",
      "Có giờ tối muộn cố định",
      "Ngày bận vẫn giữ được một trong hai khung",
  ]))

D("en", "Cuối tuần và nói",
  ("Mock và nói", [
      "Cuối tuần dài hơn ngày thường",
      "Đã làm một bài mock đủ bốn kỹ năng",
      "Đã nói với người khác, không chỉ nói một mình",
      "Nói được việc đang làm trong khoảng một phút",
      "Nói được một môn trên bảng điểm mà APS có thể hỏi",
  ]),
  ("Kho từ", [
      "Repo english-learning đã được mở để học, không chỉ để trên GitHub",
      "Một buổi học ngắn hơn lúc danh sách 3000 từ còn quá dài",
  ]))

D("dsa", "Đúng chữ trên sơ đồ",
  ("Tài liệu", [
      "Mở được nhóm Chrome của DSA",
      "Mở được Notion tài liệu DSA",
      "Chỉ được một khóa đang học, không nhảy khóa mỗi tuần",
      "Viết được đích của DSA trong một câu, ví dụ xong các đầu mục trên sơ đồ và nộp được bài mỗi ngày",
  ]))

D("dsa", "1. Phân tích độ phức tạp",
  ("Ký hiệu", [
      "Big-O là cận trên",
      "Theta là cận chặt",
      "Omega là cận dưới",
      "Phân biệt độ phức tạp thời gian và bộ nhớ",
  ]),
  ("Tính trên code", [
      "Vòng lặp lồng nhau",
      "Đệ quy có cây lời gọi",
      "Chi phí trung bình của một thao tác",
      "Master theorem với ba trường hợp",
      "Nhìn một hàm và nói được độ phức tạp trước khi chạy",
  ]))

D("dsa", "2. Cấu trúc dữ liệu",
  ("Chọn cấu trúc", [
      "Tra cứu nhiều thì nghĩ tới hash hoặc cây đã sắp",
      "Cần thứ tự chèn thì nghĩ tới list hoặc linked hash",
      "Cần min hoặc max liên tục thì nghĩ tới heap",
      "Cần hai đầu thì nghĩ tới deque",
      "Nói được giá của chèn, xóa, tìm trên array, list, hash, tree, heap",
  ]))

D("dsa", "3. Mảng và danh sách liên kết",
  ("Mảng", [
      "Mảng tĩnh và mảng động",
      "Vì sao chèn vào giữa mảng tốn tuyến tính",
      "Địa chỉ nhớ liên tiếp giúp duyệt tuần tự nhanh",
  ]),
  ("Danh sách", [
      "Danh sách đơn, đôi, vòng",
      "Chèn và xóa khi đang giữ con trỏ tới nút",
      "Tìm nút giữa, đảo danh sách, phát hiện vòng",
  ]),
  ("Kỹ thuật", [
      "Hai con trỏ cùng chiều",
      "Hai con trỏ ngược chiều",
      "Cửa sổ trượt giữ một đoạn thỏa điều kiện",
  ]))

D("dsa", "5. Ngăn xếp và hàng đợi",
  ("Stack", [
      "Vào sau ra trước",
      "Khớp dấu ngoặc",
      "Duyệt sâu bằng stack",
      "Hoàn tác một thao tác",
  ]),
  ("Queue", [
      "Vào trước ra trước",
      "Deque lấy được cả hai đầu",
      "Duyệt rộng bằng queue",
      "Cửa sổ trượt lấy max bằng deque",
      "Làm stack bằng hai queue, hoặc queue bằng hai stack",
  ]))

D("dsa", "6. Bảng băm",
  ("Bên trong", [
      "Hàm băm và bucket",
      "Đụng độ nối dây hoặc dò ô trống",
      "Hệ số tải và lúc cần nới bảng",
      "Vì sao thao tác trung bình là hằng",
  ]),
  ("Bài", [
      "Đếm tần suất",
      "Tìm cặp có tổng cho trước",
      "Nhóm các phần tử giống nhau",
  ]))

D("dsa", "7. Cây",
  ("Duyệt", [
      "Duyệt trước, giữa, sau",
      "Duyệt theo mức",
      "Biết duyệt giữa trên cây tìm kiếm ra dãy tăng",
  ]),
  ("Cây tìm kiếm", [
      "Tìm, chèn, xóa trên cây nhị phân tìm kiếm",
      "Trường hợp xóa nút có hai con",
      "Cây lệch làm tìm kiếm thành tuyến tính",
      "Vì sao cần cây cân bằng, ở mức kể được chứ chưa cần tự viết cây đỏ đen",
  ]),
  ("Dạng khác", [
      "Trie cho tiền tố",
      "Nói được cha, con, lá, chiều cao, độ sâu",
  ]))

D("dsa", "8. Đống",
  ("Heap", [
      "Heap nhị phân trên mảng",
      "Đẩy lên khi chèn",
      "Đẩy xuống khi lấy gốc",
      "Lấy min hoặc max trong thời gian log",
  ]),
  ("Dùng", [
      "Hàng đợi ưu tiên",
      "Lấy K phần tử lớn nhất",
      "Heap sort ở mức kể được các bước",
  ]))

D("dsa", "9. Tìm kiếm",
  ("Nhị phân", [
      "Mảng phải đã sắp",
      "Mỗi bước bỏ một nửa",
      "Biên trái và biên phải",
      "Tìm giá trị nhỏ nhất thỏa một điều kiện",
      "Biết khi nào không được dùng tìm nhị phân",
  ]))

D("dsa", "10. Phân loại",
  ("Chậm", [
      "Sắp xếp chọn",
      "Sắp xếp chèn",
      "Sắp xếp nổi bọt",
      "Vì sao nhóm này ở mức n bình phương",
  ]),
  ("Nhanh", [
      "Merge sort, ổn định",
      "Quick sort, chọn pivot, trường hợp xấu",
      "Sort của thư viện dùng khi nào, và khi nào phải tự viết",
  ]))

D("dsa", "11. Chia để trị",
  ("Khung", [
      "Chia thành bài cùng dạng nhỏ hơn",
      "Giải tới trường hợp dừng",
      "Gộp kết quả",
      "Viết được merge sort từ đầu",
      "Đếm cặp nghịch thế hoặc một bài gộp khác",
  ]))

D("dsa", "12. Hồi quy",
  ("Đệ quy", [
      "Có trường hợp dừng",
      "Mỗi lời gọi nhỏ hơn",
      "Thấy được chồng lời gọi",
      "Đổi một đệ quy đuôi thành vòng lặp",
  ]),
  ("Quay lui", [
      "Chọn một phương án",
      "Đi tiếp",
      "Bỏ chọn khi quay ra",
      "Cắt nhánh khi biết phương án đó hỏng",
      "Sinh hoán vị hoặc đặt quân hậu ở mức tự viết được",
  ]))

D("dsa", "13. Lập trình động",
  ("Ý", [
      "Bài có các bài con trùng nhau",
      "Ghi nhớ kết quả đã tính",
      "Viết được công thức truy hồi trước khi viết vòng lặp",
  ]),
  ("Bảng", [
      "Một chiều",
      "Hai chiều",
      "Biết ô nào là đáp án",
  ]),
  ("Bài mẫu", [
      "Ba lô 0-1",
      "Đường đi trên lưới",
      "Xâu con chung dài nhất",
      "Phân biệt được với bài tham lam",
  ]))

D("dsa", "14. Thuật toán tham lam",
  ("Khi nào đúng", [
      "Mỗi bước chọn phương án trông tốt nhất lúc đó",
      "Chứng minh được chọn đó không làm hỏng lời giải",
      "Có ví dụ chứng tỏ tham lam sai nếu đổi đề một chút",
      "Bài xếp lịch hoặc chọn khoảng không giao nhau",
  ]))

D("dsa", "Đồ thị và nhịp đang học",
  ("Đồ thị", [
      "Đỉnh và cạnh",
      "Ma trận kề và danh sách kề",
      "Có hướng và vô hướng, có trọng số",
      "BFS khi cần ít cạnh nhất",
      "DFS khi cần đi sâu hoặc phát hiện chu trình",
      "Dijkstra khi trọng số không âm",
      "Cây khung nhỏ nhất, Kruskal hoặc Prim ở mức kể bước",
  ]),
  ("Nhịp repo", [
      "Thứ Năm học một chủ đề",
      "Mỗi ngày một bài",
      "Commit bài lên GitHub",
      "Ngày 1 đến ngày 8 đã có trong dsa-study",
      "Biết ngày tiếp theo là ngày 9",
  ]))

D("java", "Đích bạn ghi trong nhánh Note",
  ("Bốn mức của một concept", [
      "Kể được concept bằng lời của mình",
      "Dùng concept trong một đoạn code đang chạy",
      "Chỉ người khác chỗ đúng và chỗ sai",
      "Code đó có test",
      "Khi lỗi, đọc được stack trace tới dòng mình viết",
  ]))

D("java", "Core",
  ("Máy và kiểu", [
      "JDK để biên dịch, JRE để chạy, JVM để thực thi bytecode",
      "Classpath chỉ tới class và jar cần",
      "int, long, double, boolean là kiểu nguyên thủy",
      "String và mảng là kiểu tham chiếu",
      "So sánh nguyên thủy bằng dấu bằng, so sánh đối tượng bằng equals khi cần giá trị",
  ]),
  ("String và lỗi", [
      "String không đổi sau khi tạo",
      "String pool",
      "StringBuilder khi nối nhiều chuỗi trong một luồng",
      "Checked exception phải khai báo hoặc bắt",
      "Unchecked exception là lỗi lập trình",
      "finally chạy cả khi đã return trong try",
      "Viết được một exception của riêng mình",
      "Nói được một tính năng Java mới mà mình thực sự dùng",
  ]))

D("java", "OOP",
  ("Thành phần", [
      "Class là khuôn, object là thể hiện",
      "State nằm ở field, behavior nằm ở method",
      "Constructor chạy khi new",
      "Static thuộc class, instance thuộc object",
  ]),
  ("Bốn trụ", [
      "private giữ dữ liệu, getter khi cần đọc",
      "extends một class cha",
      "Override thay hành vi, overload khác chữ ký",
      "Upcast giấu bớt method, downcast phải chắc kiểu",
      "Abstract class có thể có code sẵn, interface là hợp đồng",
      "Default method trên interface",
  ]))

D("java", "Collection và generic",
  ("Chọn lớp", [
      "ArrayList khi cần chỉ số",
      "LinkedList khi cần chèn giữa và đã có vị trí",
      "HashSet khi cần tập không trùng",
      "LinkedHashSet khi cần thêm thứ tự chèn",
      "TreeSet khi cần thứ tự sắp",
      "HashMap cho khóa-giá trị",
      "LinkedHashMap giữ thứ tự",
      "TreeMap sắp theo khóa",
  ]),
  ("Bên trong map", [
      "Hash code chọn bucket",
      "Đụng độ thì nhiều phần tử trong một bucket",
      "Bucket dài có thể thành cây",
      "Comparable nằm trong class, Comparator đưa từ ngoài",
  ]),
  ("Generic", [
      "Tham số kiểu T",
      "Giới hạn T extends một kiểu",
      "Wildcard extends và super",
      "Type erasure: lúc chạy không còn kiểu generic",
  ]))

D("java", "I/O, tuần tự hóa, test",
  ("I/O", [
      "InputStream và OutputStream cho byte",
      "Reader và Writer cho ký tự",
      "BufferedReader khi đọc từng dòng",
      "Đóng stream, dùng try-with-resources",
  ]),
  ("Tuần tự hóa", [
      "Serializable đánh dấu class được ghi object",
      "serialVersionUID khi class đổi mà vẫn muốn đọc dữ liệu cũ",
      "transient bỏ field khỏi bản ghi",
  ]),
  ("Test", [
      "Một test JUnit 5 kiểm tra một hành vi",
      "Mockito giả một phụ thuộc",
      "Đổi tên và tách hàm mà test vẫn xanh",
      "Chỉ được một nguyên tắc SOLID trên một class mình vừa sửa",
  ]))

D("java", "Luồng",
  ("Vòng đời", [
      "Tạo bằng Runnable hoặc bằng Thread",
      "NEW trước start",
      "RUNNABLE khi được lập lịch",
      "BLOCKED khi chờ monitor",
      "WAITING và TIMED_WAITING khi chờ có thời hạn hoặc không",
      "TERMINATED khi run xong",
  ]),
  ("An toàn", [
      "Critical section là đoạn không được hai luồng cùng vào",
      "synchronized lấy monitor của object",
      "volatile để luồng khác thấy giá trị mới",
      "Biết volatile không thay cho cộng dồn an toàn",
  ]))

D("java", "Spring",
  ("Core và Boot", [
      "IoC container tạo và giữ bean",
      "Dependency injection đưa phụ thuộc từ ngoài vào",
      "Singleton một bean cho cả ứng dụng, prototype một bean mỗi lần xin",
      "AOP chèn việc trước hoặc sau một method",
      "Starter kéo một bộ phụ thuộc",
      "application.yml là cấu hình",
      "Actuator cho health",
  ]),
  ("Web và bảo mật", [
      "Một API REST trả ResponseEntity",
      "ControllerAdvice bắt lỗi chung",
      "MVC là một request một luồng",
      "WebFlux là luồng không chặn",
      "JWT là token mang claim",
      "OAuth2 phân vai trò người dùng và ứng dụng",
      "Phân quyền theo vai trò trên một endpoint",
  ]))

D("java", "ORM",
  ("JDBC và pool", [
      "JDBC mở connection, tạo statement, đọc result set",
      "HikariCP mượn connection rồi trả",
  ]),
  ("JPA", [
      "Entity map một bảng",
      "Many-to-one và one-to-many",
      "Lazy chưa đọc tới thì chưa query",
      "Eager đọc luôn",
      "Cascade quyết định thao tác có lan sang bảng liên quan không",
      "N+1 là một câu lấy cha rồi mỗi cha một câu lấy con",
      "JPQL, native query, Specification",
  ]),
  ("Transaction", [
      "Transactional gom nhiều câu thành một đơn vị",
      "Propagation khi method gọi method",
      "Isolation khi hai transaction đọc cùng hàng",
  ]))

D("java", "Kiến trúc và hệ phân tán",
  ("Hàng đợi", [
      "Producer gửi, consumer nhận",
      "Topic kiểu Kafka, queue kiểu RabbitMQ",
      "Biết message có thể tới hơn một lần",
  ]),
  ("Cache và service", [
      "Redis giữ dữ liệu nóng",
      "Cacheable và CacheEvict",
      "Service discovery để tìm địa chỉ service",
      "API gateway là cửa vào",
      "Trace đi qua nhiều service",
      "Circuit breaker ngắt khi phía kia lỗi liên tục",
  ]))

D("java", "JVM, GC, concurrency sâu",
  ("JVM", [
      "ClassLoader ủy quyền cho loader cha trước",
      "Interpreter chạy từng lệnh, JIT biên dịch đoạn nóng",
      "C1 và C2 là hai mức JIT",
      "Eden và Survivor cho object mới",
      "Old cho object sống lâu",
      "Metaspace nằm ngoài heap",
      "Mỗi luồng có stack frame",
  ]),
  ("Bộ nhớ và GC", [
      "Happens-before là thứ tự một luồng được phép thấy",
      "False sharing là hai biến nằm cùng dòng cache",
      "Mark, sweep, compact",
      "Stop-the-world là lúc ứng dụng dừng để GC",
      "G1 chia heap thành region",
      "ZGC và Shenandoah nhằm pause ngắn",
      "Đọc một dòng GC log",
      "Heap dump khi OOM",
      "Thread dump khi ứng dụng đứng",
      "Xms và Xmx",
  ]),
  ("Khóa", [
      "ReentrantLock khóa tường minh",
      "ReadWriteLock nhiều luồng đọc",
      "Semaphore giới hạn số luồng",
      "CountDownLatch chờ đủ số lần",
      "AtomicInteger dùng CAS",
      "ConcurrentHashMap chịu nhiều luồng ghi",
      "Virtual thread nhẹ hơn thread nền tảng",
      "Structured concurrency chờ cả nhóm việc con",
  ]))

D("java", "I/O hiệu năng và bytecode",
  ("NIO", [
      "Channel đọc buffer",
      "Selector theo dõi nhiều channel",
      "ByteBuffer có position và limit",
      "I/O bất đồng bộ không giữ một luồng cho mỗi socket",
  ]),
  ("Đo và bytecode", [
      "Off-heap không nằm trong heap GC",
      "JMH đo một đoạn nhỏ",
      "JFR ghi sự kiện lúc chạy",
      "invokedynamic là một lệnh bytecode",
      "Java agent sửa bytecode lúc nạp class",
      "Native image biên dịch trước, khởi động nhanh, đổi đánh đổi reflection",
  ]))

D("db", "Cơ bản",
  ("Mô hình", [
      "Thực thể, quan hệ, thuộc tính trên ERD",
      "Khóa chính xác định một dòng",
      "Khóa ngoại trỏ sang khóa chính",
      "1NF là mỗi ô một giá trị",
      "2NF và 3NF bỏ phụ thuộc thừa",
      "Denormalize khi cố ý chấp nhận trùng để đọc nhanh",
  ]),
  ("SQL", [
      "CREATE và ALTER",
      "INSERT, UPDATE, DELETE",
      "SELECT lọc bằng WHERE",
      "JOIN đúng cột",
      "GROUP BY rồi HAVING",
      "Subquery trả một giá trị hoặc một tập",
      "BEGIN, COMMIT, ROLLBACK",
  ]),
  ("Bài đã làm", [
      "PostgreSQL chạy trên máy hoặc Docker",
      "Có một lược đồ cho app thật, ShopMini hoặc hồ sơ bệnh viện",
      "Một câu join từ bốn bảng",
      "Mở được DBeaver hoặc pgAdmin",
      "B-tree thu hẹp khoảng khóa thay vì quét cả bảng",
  ]))

D("db", "Nâng cao",
  ("Câu lệnh", [
      "ROW_NUMBER đánh số trong nhóm",
      "RANK nhảy số khi hòa",
      "LAG và LEAD lấy dòng kề",
      "CTE đặt tên cho một câu con",
      "CTE đệ quy đi cây hoặc đồ thị",
      "View là câu đã lưu",
      "Materialized view lưu kết quả",
      "Trigger chạy khi có ghi",
  ]),
  ("Kế hoạch và index", [
      "EXPLAIN ANALYZE cho thời gian thật",
      "Index B-tree, hash, GIN, GiST",
      "Index ghép theo thứ tự cột trong câu hỏi",
      "Partial index chỉ một phần dòng",
      "Nested loop, hash join, merge join",
  ]),
  ("Đồng thời và vận hành", [
      "WAL ghi nhật ký trước khi nhận đã commit",
      "Buffer pool giữ page nóng",
      "MVCC đọc bản cũ thay vì khóa hết",
      "Mức isolation đổi chuyện một transaction thấy gì",
      "Deadlock là hai bên chờ nhau",
      "Backup logic và backup vật lý",
      "PITR trả về một thời điểm",
      "Đã restore thử",
      "RBAC cấp quyền theo vai trò",
      "Đã có bảng hàng chục triệu dòng và làm một câu chậm nhanh hơn bằng index",
  ]))

D("db", "Bên trong engine",
  ("Đĩa và khóa", [
      "Page là đơn vị đọc ghi",
      "B+ tree tách page khi đầy",
      "LSM ghi memtable rồi đổ thành file đã sắp",
      "Lock manager cấp khóa dòng hoặc trang",
      "Page cache của hệ điều hành và direct I/O",
  ]),
  ("Sự cố", [
      "Ước lượng RAM theo working set",
      "IOPS khi nhiều đọc ngẫu nhiên",
      "CPU đầy, RAM đầy, pool cạn, I/O wait là bốn kiểu kẹt khác nhau",
      "Đã đọc một phần source hoặc một chương sách về storage của PostgreSQL, Redis hoặc SQLite",
      "SQL Performance Explained gắn với phase index của sql-learning",
  ]))

D("db", "Scale",
  ("Nhân bản", [
      "Replication bất đồng bộ có trễ",
      "Replication đồng bộ chờ replica",
      "Read replica cho câu đọc",
      "Failover chuyển primary",
      "Patroni hoặc Orchestrator là công cụ làm việc đó",
  ]),
  ("Chia dữ liệu", [
      "Partition range, hash, list vẫn trên một cụm logic",
      "Shard đưa dữ liệu ra nhiều máy",
      "Consistent hashing khi thêm máy",
  ]),
  ("Nhiều loại kho", [
      "Redis cho cache",
      "MongoDB cho tài liệu",
      "Cassandra cho ghi rộng",
      "Neo4j cho quan hệ đồ thị",
      "pgvector hoặc Milvus cho vector",
      "CockroachDB hoặc TiDB khi cần SQL và scale ngang",
      "OLTP cho giao dịch, OLAP cho phân tích",
      "Star schema và snowflake schema",
      "ClickHouse, BigQuery hoặc Snowflake là kho cột",
      "Debezium đọc log để CDC",
      "Đã dựng 1 primary và 2 replica bằng Docker Compose",
      "Đổi cột bảng lớn mà app không dừng",
      "Một đường từ OLTP sang Elasticsearch hoặc kho phân tích",
      "ShopMini đã chạy schema và seed",
  ]))

D("devops", "Nhịp",
  ("Ngày và cuối tuần", [
      "Ngày làm việc chỉ đọc và làm task có sẵn",
      "Cuối tuần mới dựng lab mới",
      "Đã đi một vòng CI của dự án đang làm",
      "Viết lại được một sự cố mạng: triệu chứng, nguyên nhân, cách xử lý",
      "Lab dựng bằng Cursor có ghi lệnh đã chạy",
      "Đã chọn thi một chứng chỉ, hoặc đã ghi là chưa thi",
  ]))

D("devops", "EKS cuối tuần",
  ("Từng lớp", [
      "Dockerfile và image",
      "Docker Compose cho máy local",
      "GitHub Actions chạy khi push",
      "Terraform tạo hạ tầng",
      "EKS là Kubernetes trên AWS",
      "Argo CD kéo manifest từ git",
      "ECR giữ image",
      "Nexus giữ artifact",
      "SonarQube chấm code",
      "Trivy quét lỗ hổng image",
      "Kyverno chặn manifest sai chính sách",
      "Falco báo hành vi lạ lúc chạy",
      "Prometheus lấy metric",
      "Sau buổi lab thì destroy và có cảnh báo billing",
  ]))

D("devops", "Platform lab tại nhà",
  ("P0 đến P10", [
      "P0: đủ RAM, Ubuntu Server, SSH bằng key, IP giữ chỗ, /data còn sau reboot",
      "CA nội bộ",
      "Traefik nhận request",
      "Gitea Actions build",
      "Argo CD báo Synced và Healthy cho một app mẫu",
      "Luồng push, registry, đổi tag GitOps, Argo CD, k3s",
      "Vault, Grafana, quality gate, canary, backup là các phase sau",
  ]))

D("pattern", "Nhịp system design",
  ("Mỗi ngày làm việc", [
      "Một chủ đề từ khóa hoặc từ system-design-primer",
      "Một demo nhỏ",
      "Demo có test, không chỉ có lời giải thích",
  ]))

D("pattern", "Pattern hướng đối tượng",
  ("Tạo và cấu trúc", [
      "Factory chọn class cụ thể ở một chỗ",
      "Builder lắp object nhiều field",
      "Singleton chỉ khi thực sự cần một thể hiện",
      "Adapter đổi giao diện cũ sang giao diện đang cần",
      "Facade gom nhiều lời gọi thành một",
      "Decorator thêm việc mà không sửa class gốc",
      "Proxy đứng trước đối tượng thật",
  ]),
  ("Hành vi", [
      "Strategy đổi thuật toán lúc chạy",
      "Observer báo cho nhiều chỗ khi có sự kiện",
      "Command biến một việc thành object",
      "Template method giữ khung, lớp con điền bước",
      "Một nguyên tắc SOLID vừa áp lên code thật",
  ]))

D("pattern", "Microservice",
  ("Ranh giới", [
      "Tách service khi đổi và triển khai độc lập",
      "Giữ một app khi dữ liệu và đội còn nhỏ",
      "Mỗi service sở hữu dữ liệu của nó",
      "Hợp đồng API được ghi lại",
      "API gateway là cửa ngoài",
  ]),
  ("Lỗi và quan sát", [
      "Gọi đồng bộ khi cần trả lời ngay",
      "Outbox hoặc saga khi việc kéo dài qua nhiều service",
      "Idempotency để gửi lại không nhân đôi",
      "Timeout, retry, circuit breaker",
      "Một request có log, metric và trace",
  ]))

D("pattern", "Bài thiết kế",
  ("Khối chung", [
      "Ước lượng số request và dung lượng",
      "Scale phần đọc bằng replica hoặc cache",
      "Scale phần ghi bằng hàng đợi hoặc shard",
      "Nói được mất gì khi chọn consistency hoặc availability",
  ]),
  ("Một bài làm xong", [
      "Rút gọn URL hoặc bài tương đương, có ước lượng lưu trữ",
      "Bảng tin hoặc bài đọc nhiều",
      "Chat hoặc thông báo có hàng đợi",
  ]))

D("ai", "Nhịp",
  ("Lịch", [
      "Thứ Hai có một khối AI",
      "Thứ Ba có một khối AI",
      "Cuối tuần xem một khóa video tới một mốc ghi được",
      "Ghi được tên chứng chỉ đang học",
      "Đọc một bài về agent và ghi lại ba ý",
  ]))

D("ai", "Nền",
  ("Toán đủ để đọc", [
      "Vector và ma trận",
      "Nhân ma trận với vector",
      "Xác suất, kỳ vọng",
      "Bayes ở mức đọc một công thức",
      "Gradient chỉ hướng làm hàm lỗi giảm",
  ]))

D("ai", "Học máy",
  ("Có giám sát", [
      "Hồi quy dự đoán số",
      "Phân loại dự đoán nhãn",
      "Tập train, validation, test",
      "Overfitting là thuộc tập train nhưng tệ trên tập mới",
      "Precision và recall",
  ]),
  ("Dạng khác", [
      "Cây quyết định chia theo thuộc tính",
      "Ensemble gom nhiều mô hình",
      "Phân cụm không cần nhãn",
  ]))

D("ai", "Mạng và mô hình ngôn ngữ",
  ("Mạng", [
      "Lớp, trọng số, activation",
      "Backpropagation kể được là truyền lỗi ngược",
      "CNN cho dữ liệu có lưới như ảnh",
      "RNN cho chuỗi, biết hạn chế chuỗi dài",
      "Attention để một token nhìn các token khác",
      "Context là số token mô hình nhận",
  ]),
  ("Dùng mô hình", [
      "Prompt là phần mình đưa vào",
      "Temperature đổi độ phân tán câu trả lời",
      "Hallucination là câu trông đúng nhưng không có căn",
      "RAG cắt tài liệu, nhúng, truy hồi, rồi đưa vào prompt",
      "Đã chạy kotaemon với một file của mình",
      "Agent gọi tool và có thể lặp sai",
      "Có một bộ câu hỏi đáp để chấm pipeline RAG",
  ]))

D("de", "Đường dữ liệu",
  ("Các khúc", [
      "Ingestion lấy dữ liệu từ nguồn",
      "Batch chạy theo lô",
      "Stream xử lý từng sự kiện",
      "Workflow đặt lịch và phụ thuộc giữa các bước",
      "Lake giữ dữ liệu thô",
      "Kho dữ liệu giữ dữ liệu đã mô hình",
      "CDC lấy thay đổi từ database ứng dụng",
      "Có kiểm tra dữ liệu thiếu hoặc sai trước khi người khác dùng",
  ]))

D("de", "Nhóm tool trong repo",
  ("Đọc danh mục", [
      "Chỉ một nhóm tool vào một lúc",
      "Với một tool, viết được một câu nó làm và một câu nó không làm",
      "Đã chạy một ví dụ nhỏ rồi mới sang tool khác",
      "Database, filesystem, serialize",
      "Dashboard, ELK, monitoring",
      "Dataset mẫu để thử",
  ]))

D("pm", "Việc trong sprint",
  ("Một đợt việc", [
      "Mục tiêu viết trong vài câu",
      "Việc nhỏ có định nghĩa xong",
      "Ước lượng kèm phần chưa chắc",
      "Rủi ro và việc sẽ làm nếu rủi ro xảy ra",
      "Biết ai quyết và ai dùng",
      "Báo cáo có ba phần: xong, kẹt, cần",
  ]))

D("pm", "Chất lượng bàn giao",
  ("Giữ việc", [
      "Phạm vi đổi thì được ghi lại",
      "Review có tiêu chí, không chỉ cảm giác",
      "Sau đợt có một việc giữ và một việc đổi",
      "Ghi chú đủ để người khác làm tiếp",
  ]))


def slugify(text):
    table = str.maketrans(
        "àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ",
        "aaaaaaaaaaaaaaaaaeeeeeeeeeeeiiiiiooooooooooooooooouuuuuuuuuuuyyyyyd",
    )
    s = text.lower().translate(table)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:56] or "muc"


def load_source():
    text = SRC.read_text(encoding="utf-8")
    m = re.search(r'<script type="application/json" id="data">\s*(.*?)\s*</script>', text, re.S)
    return json.loads(m.group(1))


def shell(title, body, depth):
    prefix = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="utf-8" />
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" href="{prefix}site.css" />
</head>
<body>
<main class="sheet">
{body}
</main>
<script src="{prefix}site.js"></script>
</body>
</html>
"""


def crumbs(root_href, parts):
    bits = [f'<a href="{html.escape(root_href)}">Tất cả mảng</a>']
    for href, label in parts:
        if href:
            bits.append(f'<a href="{html.escape(href)}">{html.escape(label)}</a>')
        else:
            bits.append(html.escape(label))
    return '<p class="crumbs">' + " · ".join(bits) + "</p>"


def write(path, title, body, depth):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(shell(title, body, depth), encoding="utf-8")


def main():
    data = load_source()
    seen = set()
    sections_meta = []
    for section in data:
        sid = section["id"]
        folder = FOLDERS[sid]
        children = []
        used_slugs = set()
        for group in section["groups"]:
            slug = slugify(group["title"])
            base = slug
            n = 2
            while slug in used_slugs:
                slug = f"{base}-{n}"
                n += 1
            used_slugs.add(slug)
            items = [list(row) for row in group["items"]]
            groups_out = [{"title": "Mục đã có", "items": items}]
            seq = 1
            for subtitle, lines in DEEP.get((sid, group["title"]), []):
                deep_items = []
                for line in lines:
                    iid = f"{sid}-{slug}-s{seq}"
                    seq += 1
                    if iid in seen or any(r[0] == iid for r in items):
                        raise SystemExit("trùng id " + iid)
                    seen.add(iid)
                    deep_items.append([iid, line, "đi sâu"])
                groups_out.append({"title": subtitle, "items": deep_items})
            for row in items:
                if row[0] in seen:
                    raise SystemExit("trùng id gốc " + row[0])
                seen.add(row[0])
            all_ids = [row[0] for g in groups_out for row in g["items"]]
            children.append({
                "slug": slug,
                "title": group["title"],
                "groups": groups_out,
                "ids": all_ids,
            })
        sections_meta.append({"section": section, "folder": folder, "children": children})

    for meta in sections_meta:
        section = meta["section"]
        folder = meta["folder"]
        children = meta["children"]
        for i, child in enumerate(children):
            prev_l = children[i - 1] if i else None
            next_l = children[i + 1] if i + 1 < len(children) else None
            pager = '<div class="pager">'
            if prev_l:
                pager += f'<a href="{prev_l["slug"]}.html">Trước<br>{html.escape(prev_l["title"])}</a>'
            else:
                pager += "<span></span>"
            if next_l:
                pager += f'<a href="{next_l["slug"]}.html">Sau<br>{html.escape(next_l["title"])}</a>'
            else:
                pager += "<span></span>"
            pager += "</div>"
            sib = '<div class="cards">' + "".join(
                f'<a class="card" href="{c["slug"]}.html"><b>{html.escape(c["title"])}</b><span data-roll="{",".join(c["ids"])}">0 / 0</span></a>'
                for c in children if c is not child
            ) + "</div>"
            links = ""
            if section.get("links"):
                links = '<p class="links">' + "".join(
                    f'<a href="{html.escape(href)}">{html.escape(name)}</a>' for name, href in section["links"]
                ) + "</p>"
            ids_attr = ",".join(child["ids"])
            body = "\n".join([
                crumbs("../index.html", [("index.html", section["title"]), ("", child["title"])]),
                f"<h1>{html.escape(child['title'])}</h1>",
                f"<p class=\"lead\">{html.escape(section['blurb'])} Phần “đi sâu” là các mục nhỏ hơn để tick khi đã biết từng việc, không chỉ biết tên chương.</p>",
                '<div class="stats">',
                f'<div class="stat"><b id="stat-done" data-roll="{ids_attr}">0 / 0</b><span>Mục đã tick trên trang này</span></div>',
                f'<div class="stat"><b id="stat-left">0</b><span>Mục chưa tick</span></div>',
                f'<div class="stat"><b>{len(children)}</b><span>Trang trong mảng này</span></div>',
                '<div class="stat"><b>Đi sâu</b><span>Tick từng việc nhỏ</span></div>',
                "</div>",
                links,
                pager,
                '<div class="bar"><input id="q" type="search" placeholder="Tìm trên trang này" />'
                '<button type="button" id="only-open">Chỉ mục chưa tick</button>'
                '<button type="button" id="clear" data-scope="page">Xóa tick trang này</button>'
                '<div class="meter"><i id="meter"></i></div></div>',
                '<div id="root"></div>',
                "<h2>Các trang khác trong mảng</h2>",
                sib,
                f'<script type="application/json" id="data">{json.dumps(child["groups"], ensure_ascii=False)}</script>',
            ])
            write(OUT / folder / f"{child['slug']}.html", child["title"], body, 1)

        cards = "".join(
            f'<a class="card" href="{c["slug"]}.html"><b>{html.escape(c["title"])}</b><span data-roll="{",".join(c["ids"])}">0 / 0</span></a>'
            for c in children
        )
        all_ids = [i for c in children for i in c["ids"]]
        body = "\n".join([
            crumbs("../index.html", [("", section["title"])]),
            f"<h1>{html.escape(section['title'])}</h1>",
            f"<p class=\"lead\">{html.escape(section['blurb'])}</p>",
            f'<div class="stats"><div class="stat"><b data-roll="{",".join(all_ids)}">0 / 0</b><span>Đã tick trong mảng</span></div>'
            f'<div class="stat"><b>{len(children)}</b><span>Mảng con</span></div></div>',
            f'<div class="cards">{cards}</div>',
        ])
        write(OUT / folder / "index.html", section["title"], body, 1)

    root_cards = []
    grand = []
    for meta in sections_meta:
        section = meta["section"]
        ids = [i for c in meta["children"] for i in c["ids"]]
        grand.extend(ids)
        root_cards.append(
            f'<a class="card" href="{meta["folder"]}/index.html"><b>{html.escape(section["title"])}</b>'
            f'<span data-roll="{",".join(ids)}">0 / 0</span></a>'
        )
    body = "\n".join([
        "<h1>Tracklist kiến thức</h1>",
        "<p class=\"lead\">Mỗi mảng là một trang. Trong mảng, mỗi chủ đề là một trang con, có nút sang trang trước và trang sau. Tick lưu trên trình duyệt khi các trang được mở cùng một địa chỉ.</p>",
        '<div class="note"><b>Cách tick</b><p>Mục “đã có” là checklist trước. Mục “đi sâu” là từng việc nhỏ trong chủ đề đó. Ô tìm và nút chỉ hiện mục chưa tick nằm trên từng trang con.</p></div>',
        f'<div class="stats"><div class="stat"><b data-roll="{",".join(grand)}">0 / 0</b><span>Đã tick trên mọi mảng</span></div>'
        f'<div class="stat"><b>{len(sections_meta)}</b><span>Mảng</span></div>'
        f'<div class="stat"><b>{sum(len(m["children"]) for m in sections_meta)}</b><span>Trang con</span></div>'
        '<div class="stat"><b><button type="button" id="clear" data-scope="all">Xóa hết tick</button></b><span>Chỉ trên trình duyệt này</span></div></div>',
        f'<div class="cards">{"".join(root_cards)}</div>',
    ])
    write(OUT / "index.html", "Tracklist kiến thức", body, 0)
    print("pages", 1 + sum(1 + len(m["children"]) for m in sections_meta), "items", len(grand))


if __name__ == "__main__":
    main()
