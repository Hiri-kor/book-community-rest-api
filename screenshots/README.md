# 실행 결과 캡처

> 브라우저에서 Django REST Framework가 제공하는 Browsable API 화면으로 요청을 보내고 응답을 캡처했습니다.
> PUT / POST 요청은 화면 하단의 Raw data 폼(`application/json`)으로 보냈습니다.
> 스크린샷은 SSAFY 제공 원본 데이터로 실행한 화면입니다. 저장소에 포함된 샘플 데이터로 실행하면 결과가 다릅니다.

## 목차

| 번호 | 기능 | Method | URL |
|---|---|---|---|
| [F807](#f807-category_list) | 전체 카테고리 조회 | GET | `/api/v1/categories/` |
| [F808](#f808-book_list) | 전체 도서 조회 | GET | `/api/v1/books/` |
| [F809](#f809-book_detail) | 단일 도서 조회 | GET | `/api/v1/books/1/` |
| [F810](#f810-thread_list) | 전체 게시글 조회 | GET | `/api/v1/threads/` |
| [F811](#f811-thread_detail) | 게시글 조회·수정·삭제 | GET / PUT / DELETE | `/api/v1/threads/<pk>/` |
| [F812](#f812-create_thread) | 게시글 생성 | POST | `/api/v1/books/1/threads/` |
| [F813](#f813-create_comment) | 댓글 생성 | POST | `/api/v1/threads/1/comments/` |
| [F814](#f814-comment_detail) | 댓글 조회·수정·삭제 | GET / PUT / DELETE | `/api/v1/comments/<pk>/` |
| [F815](#f815-도서-검색-심화) | 도서 검색 (심화) | GET | `/api/v1/books/search/?q=` |

---

## F807 category_list

전체 카테고리의 `id`, `name`을 조회한다.

![F807](F807_category_list.png)

## F808 book_list

전체 도서의 `id`, `title`, `author`, `isbn`, `cover`를 조회한다. (70권 중 상단 일부)

![F808](F808_book_list.png)

## F809 book_detail

도서 데이터와 함께 카테고리, 게시글 목록(`id`, `title`, `content`, `reading_date`), 총 게시글 수(`thread_count`)를 조회한다.

![F809](F809_book_detail.png)

## F810 thread_list

전체 게시글의 `id`, `title`과 대상 도서의 제목을 조회한다.

![F810](F810_thread_list.png)

## F811 thread_detail

### GET — 게시글 + 대상 도서, 댓글 목록, 댓글 수

![F811 GET](F811_thread_detail_GET.png)

### PUT — 게시글 수정 (`200 OK`)

![F811 PUT](F811_thread_detail_PUT.png)

### DELETE — 게시글 삭제 (`204 No Content`)

F812에서 새로 만든 10번 게시글을 삭제했다.

![F811 DELETE](F811_thread_detail_DELETE.png)

## F812 create_thread

### POST — 1번 도서에 게시글 생성 (`201 Created`)

`title`, `content`, `reading_date`만 보내고, 대상 도서는 URL(`/books/1/`)로 판별한다.

![F812 POST](F812_create_thread_POST.png)

### GET — 허용되지 않은 Method (`405 Method Not Allowed`)

![F812 405](F812_create_thread_GET_405.png)

## F813 create_comment

### POST — 1번 게시글에 댓글 생성 (`201 Created`)

`content`만 보내고, 대상 게시글은 URL(`/threads/1/`)로 판별한다.

![F813 POST](F813_create_comment_POST.png)

### GET — 허용되지 않은 Method (`405 Method Not Allowed`)

![F813 405](F813_create_comment_GET_405.png)

## F814 comment_detail

### GET — 댓글 + 대상 게시글 제목

![F814 GET](F814_comment_detail_GET.png)

### PUT — 댓글 수정 (`200 OK`)

![F814 PUT](F814_comment_detail_PUT.png)

### DELETE — 댓글 삭제 (`204 No Content`)

F813에서 새로 만든 19번 댓글을 삭제했다.

![F814 DELETE](F814_comment_detail_DELETE.png)

## F815 도서 검색 (심화)

### '데미안' 검색 — 제목으로 검색

![F815 데미안](F815_search_demian.png)

### '한강' 검색 — 작가로 검색

![F815 한강](F815_search_hangang.png)

### 빈 검색어 — 안내 메시지 (`400 Bad Request`)

![F815 빈 검색어](F815_search_empty.png)
