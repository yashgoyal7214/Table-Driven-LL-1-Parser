#include <stdio.h>
#include "defs.h"

void readGrammar(const char *input);
void computeFirstSets(void);
void computeFollowSets(void);
void buildParseTable(void);
void simulateParse(const char *inputStr);
void printAllAsJson(void);

int main(int argc, char *argv[]) {

    if (argc < 3) {
        fprintf(stderr,
            "{\"error\": \"Usage: ll1_parser <grammar> <input>\"}\n");
        return 1;
    }

    readGrammar(argv[1]);

    if (grammar.ruleCount == 0) {
        fprintf(stderr,
            "{\"error\": \"No rules found in grammar.\"}\n");
        return 1;
    }

    computeFirstSets();
    computeFollowSets();
    buildParseTable();
    simulateParse(argv[2]);
    printAllAsJson();

    return 0;
}