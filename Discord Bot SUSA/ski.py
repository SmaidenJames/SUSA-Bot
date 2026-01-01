# ---------------- SUPPORT ----------------
OWNER_ID = 1041475305166098535

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if isinstance(message.channel, discord.DMChannel):
        try:
            # Forward DM to staff (you)
            owner = await bot.fetch_user(OWNER_ID)
            forward_embed = discord.Embed(
                title="📩 DM Received from a member",
                description=message.content,
                color=discord.Color.green()
            )
            forward_embed.set_author(name=str(message.author), icon_url=message.author.display_avatar.url)
            forward_embed.set_footer(text=f"User ID: {message.author.id}")
            await owner.send(embed=forward_embed)

            # Send a confirmation embed to the member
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
                    "- Your Friendly Neighborhood **SUSA Bot**"
                ),
                inline=False
            )
            await message.channel.send(embed=confirm_embed)

        except Exception as e:
            print(f"Error forwarding DM: {e}")
            await message.channel.send(
                "❌ Sorry, I couldn't send your message to staff. Please try again later."
            )

    # Process commands normally
    await bot.process_commands(message)