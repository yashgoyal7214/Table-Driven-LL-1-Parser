#include <string.h>
#include "defs.h"

int firstOfString(const char *str, SymbolSet *result);

void computeFirstSets() {
    for (int i = 0; i < grammar.ntCount; i++) {
        firstSet[i].symbol = grammar.nonTerminals[i];
        firstSet[i].size = 0;
    }

    int changed = 1;
    while (changed) {
        changed = 0;
        for (int r = 0; r < grammar.ruleCount; r++) {
            char left = grammar.rules[r].left;
            int row = ntIndex(left);
            const char *right = grammar.rules[r].right;

            if (right[0] == EPSILON) {
                if (addToSet(&firstSet[row], EPSILON)) changed = 1;
                continue;
            }

            int allCanVanish = 1;

for (int i = 0; right[i]; i++) {
    char sym = right[i];

    if (!isNonTerminal(sym)) {
        if (addToSet(&firstSet[row], sym)) changed = 1;
        allCanVanish = 0;   // terminal → stops chain
        break;
    } else {
        int symRow = ntIndex(sym);
        if (symRow == -1) continue;

        int hasEpsilon = 0;

        for (int j = 0; j < firstSet[symRow].size; j++) {
            char fc = firstSet[symRow].items[j];
            if (fc == EPSILON) {
                hasEpsilon = 1;
            } else {
                if (addToSet(&firstSet[row], fc)) changed = 1;
            }
        }

        if (!hasEpsilon) {
            allCanVanish = 0;
            break;
        }
    }
}

            if (allCanVanish)
                if (addToSet(&firstSet[row], EPSILON)) changed = 1;
        }
    }
}

int firstOfString(const char *str, SymbolSet *result) {
    if (!str || str[0] == '\0' || str[0] == EPSILON) {
        addToSet(result, EPSILON);
        return 1;
    }

    int allVanish = 1;

    for (int i = 0; str[i] && allVanish; i++) {
        char sym = str[i];
        allVanish = 0;

        if (!isNonTerminal(sym)) {
            addToSet(result, sym);
        } else {
            int row = ntIndex(sym);
            if (row == -1) continue;

            for (int j = 0; j < firstSet[row].size; j++) {
                char fc = firstSet[row].items[j];
                if (fc != EPSILON)
                    addToSet(result, fc);
            }

            if (setHas(&firstSet[row], EPSILON))
                allVanish = 1;
        }
    }

    if (allVanish) {
        addToSet(result, EPSILON);
        return 1;
    }

    return 0;
}

void computeFollowSets() {
    for (int i = 0; i < grammar.ntCount; i++) {
        followSet[i].symbol = grammar.nonTerminals[i];
        followSet[i].size = 0;
    }

    addToSet(&followSet[0], END_MARKER);

    int changed = 1;
    while (changed) {
        changed = 0;

        for (int r = 0; r < grammar.ruleCount; r++) {
            char lhs = grammar.rules[r].left;
            int lhsRow = ntIndex(lhs);
            const char *rhs = grammar.rules[r].right;
            int rhsLen = strlen(rhs);

            for (int i = 0; i < rhsLen; i++) {
                char sym = rhs[i];
                if (!isNonTerminal(sym)) continue;

                int symRow = ntIndex(sym);
                if (symRow == -1) continue;

                char beta[MAX_RHS_LEN];
                strncpy(beta, rhs + i + 1, MAX_RHS_LEN - 1);
                beta[MAX_RHS_LEN - 1] = '\0';

                SymbolSet temp;
                temp.size = 0;
                int betaVanishes = firstOfString(beta, &temp);

                for (int j = 0; j < temp.size; j++)
                    if (temp.items[j] != EPSILON)
                        if (addToSet(&followSet[symRow], temp.items[j]))
                            changed = 1;

                if (betaVanishes)
                    for (int j = 0; j < followSet[lhsRow].size; j++)
                        if (addToSet(&followSet[symRow], followSet[lhsRow].items[j]))
                            changed = 1;
            }
        }
    }
}