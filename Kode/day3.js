`let knight = {
  name: "King",
  hp: 100,
  stamina: 40,
  enemies: ["Slime", "Goblin", "Orc"],
  attack() {
    for (let i = 0; i < knight.enemies.length; i++) {
      console.log("King attacks " + knight.enemies[i]);

      if (knight.enemies[i] === "Orc") {
        console.log("Boss Enemy Detected");
      }
    }
    if (knight.stamina <= 50) {
      console.log("Low Stamina Warning");
    }
  },
};

knight.attack();`

function Hello() {
  return <h1>Hello React!</h1>
}