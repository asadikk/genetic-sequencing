# Homework 2: Genome Modeling

In this assignment, we will model the [human genome](https://en.wikipedia.org/wiki/Human_genome) using linked lists to represent a DNA sequence.

> [!TIP]
> If you get stuck on anything like string processing, need help with your Big-O notation, or are having trouble with your list pointers, check back through previous labs first. You can also come to office hours or ask the mailing list for help. The same resource restrictions from labs apply: only course materials, the [Python documentation](https://docs.python.org/3/), and code from previous labs and assignments. AI tools are not allowed.

### Context 
 
DNA is a sequence of individual base nucleotides including A, T, G, C. Since human DNA comprises over 3 billion base pairs, the field of bioinformatics is always investigating new efficient ways to store and process this data. One method is the Human Genome Variation Society's [HGVS nomenclature](https://hgvs-nomenclature.org/stable/), which describes how a particular sequence changes relative to a known reference sequence. It is a concise way to write variations of DNA without rewriting the entire reference sequence, and since most DNA is identical across individuals (and even across species), it is a very compact way to describe variations. In other words, since two DNA sequences are likely to be mostly identical, we just need to store what is **not the same** between them. An example:

```
ACATTTGCTTCTGACACAACTGTGTTCAC
GCATTTGCTTCTGACACAACTGTGTTCAC
```

The only difference between these two sequences is the first base nucleotide, which is `A` in the first sequence and `G` in the second sequence. HGVS notation provides a shorthand for describing these differences. For example, describing the second sequence as a variant of the first can be done with `1A>G`, since the base at position 1 swaps from `A` to `G`. Another example: `6del` describes the removal of a single nucleotide at position 6; `3_4insGGTAC` describes inserting the sequence `GGTAC` between positions 3 and 4. Multiple variants can be applied to a base sequence. 

This assignment will implement a subset of the HGVS notation and use it to model variants of some well-known genes:

- [HBB](https://www.ncbi.nlm.nih.gov/nuccore/NM_000518), in which a substitution causes sickle cell anemia
- [CFTR](https://www.ncbi.nlm.nih.gov/nuccore/NM_000492), in which a deletion relates to causes of cystic fibrosis
- [LCT](https://www.ncbi.nlm.nih.gov/nuccore/NM_002299), in which multiple variants allow adult tolerance of lactose


## Getting started

The homework repository comes with a template file `genome.py` and a set of reference genome files. 

## Part 1: Convert the DNA string to a linked list

This assignment includes a template file with some code already written for you. Review the existing code and ensure you understand how it works.

Our `DnaSequence` class is a singly-linked list that models a sequence of DNA. It has a head `Node`, and each `Node` has a single base (A, G, T, or C) and a link to the next `Node`. 

- Start by implementing your `DnaSequence.__repr__()` method to help debugging. This method should iterate through the linked list and append each `Node`'s base value to a string.

### Implement `load_data()`

Implement `load_data()` to load a DNA sequence from a file. Each text file in the repository contains a reference DNA sequence on the first line, with subsequent lines describing variants of that sequence (variants are explained in the next part). Review the files to ensure you understand the structure of a file.

In this first part, load the reference sequence into a singly-linked list, with one `Node` per base nucleotide in the sequence and the `head` node pointing to the first base in the sequence. For example, the file `demo-sequence.txt` contains the sequence `ACGTACGT`, which should become the linked list: `A -> C -> G -> T -> A -> C -> G -> T`.

**Hints:**
- In this part, you only need to read the first line in each file. 
- Each letter on this line describes a single base nucleotide, so read the first line letter-by-letter and add a new `Node` to the list for each letter. 
- When complete, you should be able to print out your `DnaSequence` and see the same string as in the file.

## Part 2: Implement the variants

In this part, we will implement sequence variants by parsing the subsequent lines in each sequence file. These variants will cause updates to the underlying base sequence, changing your linked list. 

**Hints:**

- This part of the assignment involves a lot of string processing. Review the Python [string documentation](https://docs.python.org/3/library/string.html) if you aren't familiar with it. 
- Use helper functions to keep your code readable! We can't help out if we can't understand your code.
- You do not have to handle invalid variant strings. Assume all variants are well-formed.
- Remember to use your Python debugger! It will be especially helpful for some of the complex `insertion` and `deletion` logic.

### Implement helper methods

- **Implement `find_node()`** method to return the `Node` object at the given position in the list. In HGVS notation, a genetic sequence starts indexes from 1 instead of 0. `find_node(1)` should return the head `Node`.

- **Implement `get_range()`** method to return a string containing all bases between the `start` and `end` positions. This will be useful for your insertion logic later.


### Implement `substitution()`

[Substitution](https://hgvs-nomenclature.org/stable/recommendations/DNA/substitution/) replaces a single base at the given `position` in the reference sequence with another base. In your linked list, substitution will require finding and changing a single node's value.

Substitution variants are in the format: `{position}{original base}>{new base}`. For example: `123A>G` means the base at position 123 is `A` in the reference sequence and should be changed to `G`. 

- If the base at that position doesn't match the expected reference base, or the position is out of bounds, raise an error. 
- You can identify a substitution variant because it contains `>`. No other variants contain this symbol.

**Hints:**

- Everything before `>` is the position followed by the reference base, with no separator. Everything after `>` is the new base.
- You can access the last element in a python string with the index `-1`, so `str[-1]` should return the base letter. You may also find the Python `str.isdigit()` method useful.

### Implement `deletion()`

[Deletion](https://hgvs-nomenclature.org/stable/recommendations/DNA/deletion/) removes one or more bases from the reference sequence. A deletion can occur at either a single position or over a range of positions. If a single position is defined, then exactly one base is removed from the sequence. If a range is given, then everything between the start and end positions are removed. 

Deletion variants for a single base are in the format: `{position}del`. For example: `123del` removes the single base at position 123.

Deletion variants for a range of bases are in the format `{position start}_{position end}del`. For example: `123_127del` removes the entire range of bases from position 123 to position 127, inclusive. If a range is given, the two positions will be in sequential order with the lower position first. 

- If any position is out of bounds, raise an error. 
- A variant can never delete the first or last base.
- In your linked list, deletion will require unlinking one or more consecutive nodes from the list.
- You can identify a deletion variant because it ends with `del`.

**Hints:**

- Implement deletion of a single position first, since it is the easier case.
- Strip off the trailing `del` first, then check whether what remains contains `_`. If it doesn't, then the deletion is for a single position, otherwise it is for a range.

### Implement `insertion()`

[Insertion](https://hgvs-nomenclature.org/stable/recommendations/DNA/insertion/) adds one or more new bases into the reference sequence, between two existing bases. Insertion cannot overwrite existing bases, it can only add new ones.

Insertion variants with a specific new sequence are in the form `{start position}_{end position}ins{new sequence}`. The two positions *must* be adjacent and in sequential order with the lower position first. For example, `123_124insACCT` inserts the sequence `ACCT` between positions 123 and 124. 

Insertion variants can also *copy a range* from the current sequence and are in the form `{start position}_{end position}ins{copy start}_{copy end}`. For example: `123_124ins5_8` inserts a copy of the bases at positions 5 through 8 after position 123. This copy is taken from the sequence's current state at the time the variant is applied, not from the original reference, so if an earlier variant already changed those positions then the copy should reflect the change. 

- In your linked list, insertion will require linking new nodes in between two existing ones.
- A variant can never insert before the first base or after the last base.
- You can identify an insertion variant because it contains `ins`. Insertions always start with two positions before `ins`.
- If you completed the `get_range()` method, you already have an easy way to translate a range of positions into a sequence of bases.

**Hints:**

- Handle the case of inserting a specific sequence first. Once you know this works, you can identify the sequence to copy using your `get_range()` method and adapt your code to handle the second insertion case.
- Split on `ins` first. The left side will always have two positions separated by `_`. The right side will be either a string of base letters or another two positions separated by `_`. You will need a way to tell those two cases apart. 


### Apply variants in `load_data()`

Each sequence file contains a list of variants on every line after the first (remember, the first line contains the reference sequence). Update your `load_data()` method to read each variant in the file and apply them to the reference sequence. 

- Apply variants **after** you have fully loaded the reference sequence.
- Variants are applied in the order in which they appear in the file. Positions will change as each variant is applied, so make sure you are targeting the correct positions. Your `find_node()` method will be helpful here.
- Test your code by loading each genome file in the homework repository. 
- Make sure your solution works for each. You can also try creating your own genome file if you're not sure you are handling a particular case correctly.


**Hint:** To keep your code clean, I recommend extracting your variant processing logic into separate methods. Remember, we can't help if we can't understand your code!


### Example output

```
$ python genome.py
Loading file: demo-sequence.txt
Base sequence: ACGTACGT
Variant: 3G>C
Variant: 4_6del
Variant: 4_5insTTAA
Variant: 1_2ins3_4
Result: ACGCCGTTAAT
```

## Part 3: Calculate the reverse complement

DNA is a double-helix structure in which each base on one strand pairs with a complementary base on the other. For each `A` on one side, the other will have a `T`, and for each `G` the other side will have a `C`. This is an important characteristic for DNA replication and transcription, and often a sequence will be processed by its **reverse complement**. The reverse complement of a sequence is the complement of each base in the sequence in reverse order. This part will compute the reverse complement using a stack.

### Implement a Stack

In `stack.py`, complete the Stack class to create an unbounded stack. You can choose whether to make it array-based or linked-list based.

### Implement `reverse_complement()`

Write a function that produces the reverse complement of a DNA sequence after all variants have been applied. 

| Base | Complement |
| --- | --- |
| G | C |
| C | G |
| A | T |
| T | A |

- Use your stack to reverse the sequence. 
- Traverse the sequence one element at a time, adding each to the stack. 
- Next, pop each base off the stack, compute its complement, and append it to a resulting string. 
- Print the reverse complement alongside the original sequence.

```
$ python genome.py 
Loading file: demo-sequence.txt
Original sequence:  ACGCCGTTAAT
Reverse complement: ATTAACGGCGT
```


## Reflection

- What parts of this assignment did you find the hardest? 
- Provide an analysis of the storage and runtime complexity of your `substitution`, `insertion`, and `deletion` variants. If the variant includes a range, be sure your analysis includes the size of the range.
- We wrote our DNA sequence as a linked list even though many operations involved finding elements by position. Would an array have been a better choice of a data structure? Why or why not?
- Did you use the Python debugger on this assignment? If so, how did it help? If not, why not?
- How long did you spend on this assignment? 


Write your answers in a file named `answers.txt`. Add it to your repository and commit it with the rest of your code.


## Submission instructions

- Ensure you have added your answers to `answers.txt`.
- Run `git add .` to add all changed files to the next commit.
- Run `git commit` to commit your work to the local repository.
- Run `git push` to upload your repository to Github. Please verify that all your work has actually been pushed and is accessible on github or you may not get credit for your work!
- Nothing needs to be submitted to canvas.  Your work will be reviewed and manually graded.

## Acknowledgements

HGVS nomenclature is from the [Human Genome Variation Society](https://hgvs-nomenclature.org/stable/). Genome data is from the [National Library of Medicine](https://www.ncbi.nlm.nih.gov/). 
