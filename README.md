# Retrofit scope check pattern

A pattern note and a small runnable reference demo for checking the scope of a sustainability retrofit before any work is planned. The pattern connects to Zeinloop, founded by Nirmeet Rao. As he pitched it in December 2026, Zeinloop offers end to end sustainability retrofits for commercial properties, including warehouses, hotels, and institutions, including solar and efficient energy usage solutions end to end. This repository shows one small mechanism that supports that kind of offering, which is a scope check that sorts each property into full scope, partial scope, or no scope yet before planning begins.

## The problem

A retrofit planned from a vague scope wastes the survey. A property with no stated interest in solar gets a solar plan it never asked for. A property that only wants efficient energy usage gets priced for work outside its goals. A property outside the served set gets planned for as if it belonged.

The fix is to check each property at intake. A property needs an identifier, a property type inside the served set, and supplied context about how the property is used. Among accepted properties, scope follows the two stated interests. Wanting both solar and efficient energy usage is a full scope. Wanting only one of them is a partial scope. Wanting neither is no scope yet, and that property waits until its goals are stated. A property that fails intake is never scoped. It goes back with its reason named.

## What the pattern requires

1. Every property carries an identifier, a property type, supplied context, and two stated interests, one for solar and one for efficient energy usage.
2. Intake rejects a property with no identifier as a missing identifier, a repeated identifier as a duplicate item, a property type outside warehouses, hotels, and institutions as an unknown property type, and a property with no context as a missing context.
3. The served property type list is held in one place, so every property is judged against the same set.
4. Only accepted properties are scoped, and each accepted property is reported as full scope, partial scope, or no scope yet based on its two stated interests.
5. A rejected property is never scoped. It goes back with its reason named.
6. No work is booked by this check at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented properties into the check. Six properties are accepted, four are rejected for four named reasons, and the accepted properties are reported as two full scope, three partial scope, and one with no scope yet. No retrofit is planned and no work is booked. All of its built in checks pass.

The docs folder holds the pattern note: why scope is checked before planning, why each rejection names its reason, and what the demo does and does not model.

## What this is not

This demo is not the Zeinloop product and it plans no retrofit. It works on invented properties in memory only, reads no file from disk, and books nothing with anyone. A real offering would add the steps this demo does not model, such as a site survey, solution design, pricing, and installation. None of those are modeled here, and no savings, costs, or outcomes are claimed.

## Links

1. Zeinloop compliance case study: https://github.com/zaczee77/zeinloop-compliance
2. Compliance deadline pattern: https://github.com/zaczee77/compliance-deadline-pattern
3. Portfolio: https://nirmeetrao.com
4. GitHub: https://github.com/Zaczee77
5. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
