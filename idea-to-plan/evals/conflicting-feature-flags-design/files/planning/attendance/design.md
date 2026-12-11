# Design: attendance

## Overview
A small web app where players of one team answer whether they attend the next match and the coach sees the list.

## Parts and boundaries
- Accounts (A1): magic-link sign-in; never stores passwords.
- Answers store (A2): one row per (player account, match); depends on Accounts.
- Match page (A3): depends on Answers store.

## Interfaces
- saveAnswer(accountId, matchId, choice) -> Answer; fails with NotSignedIn when there is no session.

## Decisions
- D1: every answer is tied to a logged-in account.
