#include <stdio.h>
#include "defs.h"

static int hasLeftRecursion() {
    for (int r = 0; r < grammar.ruleCount; r++)
        if (grammar.rules[r].right[0] == grammar.rules[r].left)
            return 1;
    return 0;
}

static void printJsonStr(const char *s) {
    printf("\"");
    while (*s) {
        if (*s == '"') printf("\\\"");
        else if (*s == '\\') printf("\\\\");
        else if (*s == '\n') printf("\\n");
        else putchar(*s);
        s++;
    }
    printf("\"");
}

static void printGrammarSection() {
    printf("  \"grammar\": {\n");

    printf("    \"rules\": [");
    for (int r = 0; r < grammar.ruleCount; r++) {
        if (r) printf(", ");
        printf("{\"lhs\": \"%c\", \"rhs\": \"%s\"}",
               grammar.rules[r].left,
               grammar.rules[r].right);
    }
    printf("],\n");

    printf("    \"non_terminals\": [");
    for (int i = 0; i < grammar.ntCount; i++) {
        if (i) printf(", ");
        printf("\"%c\"", grammar.nonTerminals[i]);
    }
    printf("],\n");

    printf("    \"terminals\": [");
    for (int i = 0; i < grammar.termCount; i++) {
        if (i) printf(", ");
        printf("\"%c\"", grammar.terminals[i]);
    }
    printf("],\n");

    printf("    \"has_left_recursion\": %s,\n",
           hasLeftRecursion() ? "true" : "false");
    printf("    \"has_conflict\": %s\n",
           hasConflict ? "true" : "false");
    printf("  },\n");
}

static void printFirstSets() {
    printf("  \"first_sets\": {");
    for (int i = 0; i < grammar.ntCount; i++) {
        if (i) printf(", ");
        printf("\"%c\": [", firstSet[i].symbol);

        for (int j = 0; j < firstSet[i].size; j++) {
            if (j) printf(", ");
            printf("\"%c\"", firstSet[i].items[j]);
        }
        printf("]");
    }
    printf("},\n");
}

static void printFollowSets() {
    printf("  \"follow_sets\": {");
    for (int i = 0; i < grammar.ntCount; i++) {
        if (i) printf(", ");
        printf("\"%c\": [", followSet[i].symbol);

        for (int j = 0; j < followSet[i].size; j++) {
            if (j) printf(", ");
            printf("\"%c\"", followSet[i].items[j]);
        }
        printf("]");
    }
    printf("},\n");
}

static void printParseTable() {
    printf("  \"parsing_table\": {\n");

    for (int i = 0; i < grammar.ntCount; i++) {
        if (i) printf(",\n");

        printf("    \"%c\": {", grammar.nonTerminals[i]);
        int first = 1;

        for (int j = 0; j < grammar.termCount; j++) {
            if (parseTable[i][j].ruleIndex != -1) {
                if (!first) printf(", ");
                first = 0;

                printf("\"%c\": \"%c->%s\"",
                       grammar.terminals[j],
                       grammar.nonTerminals[i],
                       parseTable[i][j].rhs);
            }
        }

        printf("}");
    }

    printf("\n  },\n");
}

static void printParseSteps() {
    printf("  \"parse_steps\": [\n");

    for (int i = 0; i < stepCount; i++) {
        if (i) printf(",\n");

        printf("    {\"stack\": ");
        printJsonStr(steps[i].stack);

        printf(", \"input\": ");
        printJsonStr(steps[i].remaining);

        printf(", \"action\": ");
        printJsonStr(steps[i].action);

        printf(", \"type\": \"%s\"}", steps[i].actionType);
    }

    printf("\n  ]\n");
}

void printAllAsJson() {
    printf("{\n");
    printGrammarSection();
    printFirstSets();
    printFollowSets();
    printParseTable();
    printParseSteps();
    printf("}\n");
}