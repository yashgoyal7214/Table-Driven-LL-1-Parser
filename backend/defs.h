#ifndef DEFS_H
#define DEFS_H

#define MAX_RULES 50
#define MAX_SYMBOLS 30
#define MAX_RHS_LEN 20
#define MAX_SET_SIZE 30
#define MAX_STACK 200
#define MAX_STEPS 500
#define MAX_STR 200
#define EPSILON 'e'
#define END_MARKER '$'

typedef struct {
    char left;
    char right[MAX_RHS_LEN];
} Rule;

typedef struct {
    Rule rules[MAX_RULES];
    int ruleCount;

    char nonTerminals[MAX_SYMBOLS];
    int ntCount;

    char terminals[MAX_SYMBOLS];
    int termCount;
} Grammar;

typedef struct {
    char symbol;
    char items[MAX_SET_SIZE];
    int size;
} SymbolSet;

typedef struct {
    char rhs[MAX_RHS_LEN];
    int ruleIndex;
} TableCell;

typedef struct {
    char stack[MAX_STR];
    char remaining[MAX_STR];
    char action[MAX_STR];
    char actionType[20];
} ParseStep;

extern Grammar grammar;
extern SymbolSet firstSet[MAX_SYMBOLS];
extern SymbolSet followSet[MAX_SYMBOLS];
extern TableCell parseTable[MAX_SYMBOLS][MAX_SYMBOLS];
extern ParseStep steps[MAX_STEPS];
extern int stepCount;
extern int hasConflict;

int isNonTerminal(char c);
int ntIndex(char c);
int termIndex(char c);
int addToSet(SymbolSet *set, char c);
int setHas(SymbolSet *set, char c);

#endif