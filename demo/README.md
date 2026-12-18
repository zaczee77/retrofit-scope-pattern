# Demo: retrofit scope check

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every property in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 scope_demo.py

## What it does

1. It receives 10 invented properties, each with an identifier, a property type, supplied context, and two stated interests.
2. Intake rejects a duplicate item, a missing identifier, an unknown property type, and a missing context, which leaves 6 accepted properties.
3. It sorts the accepted properties by their stated interests. Wanting both solar and efficient energy usage is a full scope, wanting only one is a partial scope, and wanting neither is no scope yet.
4. It reports two full scope properties, three partial scope properties, and one property with no scope yet.
5. It plans no retrofit and books no work. The work booked count stays at zero.

## Expected result

Six properties are accepted and four are rejected, one for each named reason. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Zeinloop product. It surveys no site, designs no solution, quotes no price, and books nothing with anyone. It sorts invented properties by their stated interests only, which is a first signal and not a survey or an engineering judgement.
