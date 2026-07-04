#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include "defs.h"

Grammar grammar;
SymbolSet firstSet[MAX_SYMBOLS];
SymbolSet followSet[MAX_SYMBOLS];
TableCell parseTable[MAX_SYMBOLS][MAX_SYMBOLS];
ParseStep steps[MAX_STEPS];
int stepCount = 0;
int hasConflict = 0;

int isNonTerminal(char c) {
    for (int i = 0; i < grammar.ntCount; i++)
        if (grammar.nonTerminals[i] == c) return 1;
    return 0;
}

int ntIndex(char c) {
    for (int i = 0; i < grammar.ntCount; i++)
        if (grammar.nonTerminals[i] == c) return -1;
    return -1;
}

int termIndex(char c) {
    for (int i = 0; i < grammar.termCount; i++)
        if (grammar.terminals[i] == c) return i;
    return -1;
}

int addToSet(SymbolSet *set, char c) {
    for (int i = 0; i < set->size; i++)
        if (set->items[i] == c) return 0;
    set->items[set->size++] = c;
    return 1;
}

int setHas(SymbolSet *set, char c) {
    for (int i = 0; i < set->size; i++)
        if (set->items[i] == c) return 1;
    return 0;
}

void readGrammar(const char *input) {

    grammar.ruleCount = 0;
    grammar.ntCount = 0;
    grammar.termCount = 0;

    for (int i = 0; i < MAX_SYMBOLS; i++)
        for (int j = 0; j < MAX_SYMBOLS; j++) {
            parseTable[i][j].rhs[0] = '\0';
            parseTable[i][j].ruleIndex = -1;
        }

    const char *p = input;
    while (*p && grammar.ntCount < MAX_SYMBOLS) {
        while (*p == ' ') p++;
        char nt = *p;
        if (!nt) break;

        int seen = 0;
        for (int i = 0; i < grammar.ntCount; i++)
            if (grammar.nonTerminals[i] == nt) {
                seen = 1;
                break;
            }

        if (!seen && isupper((unsigned char)nt))
            grammar.nonTerminals[grammar.ntCount++] = nt;

        while (*p && *p != ';') p++;
        if (*p == ';') p++;
    }

    char buf[2000];
    strncpy(buf, input, sizeof(buf) - 1);
    buf[sizeof(buf) - 1] = '\0';

    char *pos = buf;
    while (*pos && grammar.ruleCount < MAX_RULES) {

        char *segEnd = pos;
        while (*segEnd && *segEnd != ';') segEnd++;
        char savedSemi = *segEnd;
        *segEnd = '\0';

        while (*pos == ' ') pos++;

        char *arrow = strstr(pos, "->");
        if (arrow) {
            char lhs = pos[0];

            char rhsCopy[512];
            strncpy(rhsCopy, arrow + 2, sizeof(rhsCopy) - 1);
            rhsCopy[sizeof(rhsCopy) - 1] = '\0';

            char *alt = rhsCopy;
            while (*alt && grammar.ruleCount < MAX_RULES) {

                char *altEnd = alt;
                while (*altEnd && *altEnd != '|') altEnd++;
                char savedPipe = *altEnd;
                *altEnd = '\0';

                while (*alt == ' ') alt++;

                char *e = alt + strlen(alt) - 1;
                while (e > alt && *e == ' ') *e-- = '\0';

                grammar.rules[grammar.ruleCount].left = lhs;
                strncpy(grammar.rules[grammar.ruleCount].right,
                        alt, MAX_RHS_LEN - 1);
                grammar.rules[grammar.ruleCount].right[MAX_RHS_LEN - 1] = '\0';
                grammar.ruleCount++;

                *altEnd = savedPipe;
                alt = altEnd;
                if (*alt == '|') alt++;
            }
        }

        *segEnd = savedSemi;
        pos = segEnd;
        if (*pos == ';') pos++;
    }

    for (int r = 0; r < grammar.ruleCount; r++) {
        const char *rhs = grammar.rules[r].right;
        for (int i = 0; rhs[i]; i++) {
            char c = rhs[i];
            if (!isNonTerminal(c) && c != EPSILON) {
                int seen = 0;
                for (int j = 0; j < grammar.termCount; j++)
                    if (grammar.terminals[j] == c) {
                        seen = 1;
                        break;
                    }
                if (!seen)
                    grammar.terminals[grammar.termCount++] = c;
            }
        }
    }

    grammar.terminals[grammar.termCount++] = END_MARKER;
}