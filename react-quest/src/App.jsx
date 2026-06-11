`function Weapon(props) {
  return (
    <div>
      <h1>{props.name}</h1>
      <p>Damage: {props.damage}</p>
      <p>Rarity: {props.rarity}</p>
    </div>
  );
}

function App() {
  return <Weapon name="Sword" damage={90} rarity="Legendary" />;
}

export default App;
`;

const items = ["Slime", "Goblin", "Orc"];

function App() {
  return (
    <>
      {items.map((item, index) => (
        <p key={index}>{item} 👾</p>
      ))}
    </>
  );
}

export default App;
