---
title: 'How these recipes are tested'
weight: 8
---

## What runs every night

A GitHub workflow runs once a day, and I can also start it by hand. It uses a read only token that is kept in a GitHub secret, so it can look at data but never change it.

- **Python checks.** A script calls CVAT Online and checks the token, the paging fields, the filter in the REST API, and that the SDK filter and the REST filter give the same count. It also checks that the error described in recipe 3 is still the one CVAT returns.
- **Postman collection.** The same collection you can import from the repository runs with Newman, which is Postman's command line runner.
- **Link check.** A script follows every web link in these pages and reports the ones that no longer work.

If any check fails, the workflow opens an issue in the repository, so a recipe that goes out of date does not stay hidden.

## What is not checked every night

Recipe 4 creates a task and recipe 5 exports annotations. Both change data in the account, so they are not part of the nightly run. I ran them by hand against CVAT Online when I wrote the recipes.

## Where to look

The results of every run are on the [Actions page of the repository](https://github.com/Cydo73/cvat-api-cookbook/actions/workflows/checks.yaml). The scripts are in the `tests` folder.
