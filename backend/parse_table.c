#include <string.h>
#include "defs.h"

int firstOfString(const char *str, SymbolSet *result);

void buildParseTable() {
    hasConflict = 0;

    for (int r = 0; r < grammar.ruleCount; r++) {
        char lhs = grammar.rules[r].left;
        int lhs_row = ntIndex(lhs);
        const char *rhs = grammar.rules[r].right;

        SymbolSet first_of_rhs;
        first_of_rhs.size = 0;
        int has_epsilon = firstOfString(rhs, &first_of_rhs);

        for (int j = 0; j < first_of_rhs.size; j++) {
            char t = first_of_rhs.items[j];
            if (t == EPSILON) continue;

            int col = termIndex(t);
            if (col == -1) continue;

            if (parseTable[lhs_row][col].ruleIndex != -1)
                hasConflict = 1;

            strncpy(parseTable[lhs_row][col].rhs, rhs, MAX_RHS_LEN - 1);
            parseTable[lhs_row][col].ruleIndex = r;
        }

        if (has_epsilon) {
            int follow_row = ntIndex(lhs);

            for (int j = 0; j < followSet[follow_row].size; j++) {
                char t = followSet[follow_row].items[j];
                int col = termIndex(t);

                if (col == -1) continue;

                if (parseTable[lhs_row][col].ruleIndex != -1)
                    hasConflict = 1;

                strncpy(parseTable[lhs_row][col].rhs, rhs, MAX_RHS_LEN - 1);
                parseTable[lhs_row][col].ruleIndex = r;
            }
        }
    }
}