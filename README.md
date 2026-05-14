# SGDC Discord Member Verification Bot

A simple Python-based Discord bot developed for the **Sunway Game Development Club (SGDC)** to automate member verification inside the club’s Discord server.

## Overview

The SGDC Discord server is intended to be used only by official club members. However, Discord invite links can sometimes be shared with non-members, allowing random users to join the server.

To solve this problem, this bot verifies users based on their **Student ID**. Members enter a verification command in a specific Discord channel, and the bot checks whether the Student ID exists in an Excel sheet containing the list of active SGDC members.

If the Student ID is valid, the bot automatically verifies the user and grants access to the server.

## Purpose

The main purpose of this bot is to:

- Prevent non-members from accessing the SGDC Discord server
- Automate the member verification process
- Reduce manual workload for the secretary department
- Make the onboarding process faster and more organized
- Ensure that only active SGDC members can use the server

## How It Works

1. A user joins the SGDC Discord server.
2. The user opens the verification channel, for example:

   ```text
   #register-new-members
   ```

3. The user enters the command:
```text
/verify student_id
```
Example:
```text
/verify 12345678
```
4. The bot checks the Student ID against an Excel sheet containing active SGDC members.
5. If the Student ID exists, the bot verifies the user.
6. If the Student ID does not exist, the bot rejects the verification request.

## Key Features
- Discord slash command support
- Student ID verification
- Excel sheet-based member database
- Automatic member verification
- Helps protect the server from unauthorized users
- Reduces repetitive manual work for club officers

## Tech Stack
- Python
- Discord.py
- Excel file database
- HTTP Requests
- Environment Variables

## Bot Permissions

The bot may require the following Discord permissions:
- Read Messages / View Channels
- Send Messages
- Use Slash Commands
- Manage Roles

The bot should be given permission to assign the verified member role.

## Security Notes
- Never commit your Discord bot token to GitHub.
- Store sensitive information in a .env file.
- Add .env to .gitignore.
- Keep the member Excel sheet private if it contains personal information.
- Only authorized committee members should update the active member list.

## About the Project

This project was developed for the Sunway Game Development Club (SGDC) to improve the club’s Discord server management process. It helps automate member verification and supports the secretary department by reducing repetitive manual verification tasks.

## Author
Developed by Sanzhar Kautov
Head of Events, Sunway Game Development Club
