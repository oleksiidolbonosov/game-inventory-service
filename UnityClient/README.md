# Unity Client Example for Game Inventory Service

This folder contains a simple Unity C# script demonstrating how to call the Inventory microservice.

## Usage
1. Create a new Unity project (or open an existing one).
2. Create an empty GameObject in the scene and attach the `InventoryClient` script.
3. In the inspector set `Base Url` to point to your running service (e.g. `http://localhost:8000`).
4. Call coroutines from another MonoBehaviour, for example:
```csharp
StartCoroutine(inventoryClient.AddItem("player1", "potion", "Health Potion", 2));
StartCoroutine(inventoryClient.GetInventory("player1", (json) => Debug.Log(json)));
```
5. For production, replace the demo Authorization header with a real token.

## Notes
- Uses UnityWebRequest and supports Unity 2019+ API checks for result handling.
- This is a simple example for demo/portfolio purposes.

