#include <stdio.h>
#include <string.h>
#include "defs.h"

static void stackToString(char *stack, int top, char *out) {
    int k = 0;
    for (int i = top - 1; i >= 0; i--)
        out[k++] = stack[i];
    out[k] = '\0';
}

void simulateParse(const char *inputStr) {
    stepCount = 0;

    char input[MAX_STR];
    snprintf(input, sizeof(input), "%s$", inputStr);
    int inputPos = 0;
    int inputLen = strlen(input);

    char stack[MAX_STACK];
    int top = 0;

    stack[top++] = END_MARKER;
    stack[top++] = grammar.nonTerminals[0];
    stack[top] = '\0';

    while (top > 0 && stepCount < MAX_STEPS) {
        char topSym = stack[top - 1];
        char lookahead = (inputPos < inputLen) ? input[inputPos] : END_MARKER;

        ParseStep *step = &steps[stepCount++];
        stackToString(stack, top, step->stack);
        strncpy(step->remaining, input + inputPos, MAX_STR - 1);

        if (topSym == END_MARKER && lookahead == END_MARKER) {
            strcpy(step->action, "Accept! String is valid.");
            strcpy(step->actionType, "accept");
            break;
        }

        if (!isNonTerminal(topSym)) {
            if (topSym == lookahead) {
                snprintf(step->action, MAX_STR, "Match '%c'", lookahead);
                strcpy(step->actionType, "match");
                top--;
                inputPos++;
            } else {
                snprintf(step->action, MAX_STR,
                         "Error: expected '%c' but got '%c'", topSym, lookahead);
                strcpy(step->actionType, "error");
                break;
            }
        } else {
            int ntRow = ntIndex(topSym);
            int termCol = termIndex(lookahead);

            if (ntRow == -1 || termCol == -1 ||
                parseTable[ntRow][termCol].ruleIndex == -1) {
                snprintf(step->action, MAX_STR,
                         "Error: no rule for [%c, %c]", topSym, lookahead);
                strcpy(step->actionType, "error");
                break;
            }

            const char *expansion =
                grammar.rules[parseTable[ntRow][termCol].ruleIndex].right;

            snprintf(step->action, MAX_STR, "%c -> %s", topSym, expansion);
            strcpy(step->actionType, "produce");

            top--;

            if (expansion[0] != EPSILON) {
                int len = strlen(expansion);
                for (int i = len - 1; i >= 0; i--)
                    stack[top++] = expansion[i];
            }
        }

        stack[top] = '\0';
    }
}