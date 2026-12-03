#include<list.h>

struct list_t {
        link_t *first;
        link_t *last;
};

struct link_t {
        link_t *next;
        int element;
};

