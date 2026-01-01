# ---------------- Member DMs the bot ----------------
if isinstance(message.channel, discord.DMChannel) and message.author.id != OWNER_ID:
    try:
        # Forward DM to owner
        owner = await bot.fetch_user(OWNER_ID)
        forward_embed = discord.Embed(
            title="📩 DM Received from a member",
            description=message.content,
            color=discord.Color.green()
        )
        forward_embed.set_author(name=str(message.author), icon_url=message.author.display_avatar.url)
        forward_embed.set_footer(text=f"User ID: {message.author.id}")
        await owner.send(embed=forward_embed)

        # Store sender ID so owner can reply later
        last_dm_senders[message.author.id] = message.author

        # Confirmation embed to member
        confirm_embed = discord.Embed(
            title="📬 Message Received!",
            color=discord.Color.blue()
        )
        confirm_embed.add_field(
            name="Hello 👋",
            value=(
                "Thank you for contacting **SUSA Support Services!**\n\n"
                "✅ An **Operations Staff™** member has received your message and will reply via DM within 24 hours.\n\n"
                "⏰ If you do not hear back, please directly DM a staff member.\n\n"
                "🙏 Thank you!\n\n"
                "From Your Friendly Neighborhood **SUSA Bot**"
            ),
            inline=False
        )
        await message.channel.send(embed=confirm_embed)

    except Exception as e:
        print(f"Error forwarding DM: {e}")
        await message.channel.send("❌ Sorry, I couldn't send your message to staff. Please try again later.")

# ---------------- Owner DMs the bot ----------------
elif isinstance(message.channel, discord.DMChannel) and message.author.id == OWNER_ID:
    # Expect owner to reply in format: !reply <user_id> <message>
    if message.content.startswith("!reply"):
        parts = message.content.split(maxsplit=2)
        if len(parts) < 3:
            await message.channel.send("❌ Usage: !reply <user_id> <message>")
            return

        user_id = int(parts[1])
        reply_message = parts[2]

        # Fetch original user
        recipient = last_dm_senders.get(user_id)
        if not recipient:
            await message.channel.send("❌ Could not find this user. Did they DM the bot first?")
            return

        try:
            # Send the message to the member
            reply_embed = discord.Embed(
                title="📩 Response from SUSA Staff",
                description=reply_message,
                color=discord.Color.orange()
            )
            reply_embed.set_footer(text="Operations Staff™")
            await recipient.send(embed=reply_embed)
            await message.channel.send("✅ Message sent to the user successfully!")

        except Exception as e:
            await message.channel.send(f"❌ Failed to send message: {e}")

# Process commands normally
await bot.process_commands(message)