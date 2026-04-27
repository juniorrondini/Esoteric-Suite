local hero = {
  name = "Stack Knight",
  hp = 34,
  attack = 9
}

local enemy = {
  name = "Null Pointer",
  hp = 26,
  attack = 7
}

local function strike(attacker, defender)
  defender.hp = math.max(0, defender.hp - attacker.attack)
  print(attacker.name .. " hits " .. defender.name .. " for " .. attacker.attack)
end

print("Lua RPG Engine")

local round = 1
while hero.hp > 0 and enemy.hp > 0 do
  print("Round " .. round)
  strike(hero, enemy)
  if enemy.hp > 0 then
    strike(enemy, hero)
  end
  round = round + 1
end

if hero.hp > 0 then
  print(hero.name .. " wins with " .. hero.hp .. " HP")
else
  print(enemy.name .. " wins with " .. enemy.hp .. " HP")
end

