typedef struct list_t list_t;
typedef struct link_t link_t;

list_t *createList();
link_t *createLink(int, int);
void insertLast(list_t *, int, int);
void updateList(list_t *,int, int);
void freeList(list_t *);
void printTerms(list_t *);

