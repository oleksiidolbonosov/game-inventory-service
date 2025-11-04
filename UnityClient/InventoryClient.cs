using System.Collections;
using System.Text;
using UnityEngine;
using UnityEngine.Networking;

public class InventoryClient : MonoBehaviour
{
    [Tooltip("Base URL of the Inventory Service")]
    public string BaseUrl = "http://localhost:8000";

    // Call to add an item
    public IEnumerator AddItem(string playerId, string itemId, string name, int qty = 1)
    {
        var payload = JsonUtility.ToJson(new ItemPayload { id = itemId, name = name, qty = qty });
        var url = $"{BaseUrl}/inventory/{playerId}/add";
        using (var req = new UnityWebRequest(url, "POST"))
        {
            byte[] bodyRaw = Encoding.UTF8.GetBytes(payload);
            req.uploadHandler = new UploadHandlerRaw(bodyRaw);
            req.downloadHandler = new DownloadHandlerBuffer();
            req.SetRequestHeader("Content-Type", "application/json");
            // demo token header placeholder
            req.SetRequestHeader("Authorization", "Bearer demo-token");
            yield return req.SendWebRequest();
#if UNITY_2020_1_OR_NEWER
            if (req.result == UnityWebRequest.Result.Success)
#else
            if (!req.isNetworkError && !req.isHttpError)
#endif
            {
                Debug.Log($"AddItem success: {req.downloadHandler.text}");
            }
            else
            {
                Debug.LogError($"AddItem failed: {req.error} | {req.downloadHandler.text}");
            }
        }
    }

    // Call to get inventory
    public IEnumerator GetInventory(string playerId, System.Action<string> onComplete = null)
    {
        var url = $"{BaseUrl}/inventory/{playerId}";
        using (var req = UnityWebRequest.Get(url))
        {
            req.SetRequestHeader("Authorization", "Bearer demo-token");
            yield return req.SendWebRequest();
#if UNITY_2020_1_OR_NEWER
            if (req.result == UnityWebRequest.Result.Success)
#else
            if (!req.isNetworkError && !req.isHttpError)
#endif
            {
                Debug.Log($"GetInventory: {req.downloadHandler.text}");
                onComplete?.Invoke(req.downloadHandler.text);
            }
            else
            {
                Debug.LogError($"GetInventory failed: {req.error} | {req.downloadHandler.text}");
                onComplete?.Invoke(null);
            }
        }
    }

    // Call to remove item
    public IEnumerator RemoveItem(string playerId, string itemId, System.Action<string> onComplete = null)
    {
        var url = $"{BaseUrl}/inventory/{playerId}/remove?item_id={UnityWebRequest.EscapeURL(itemId)}";
        using (var req = UnityWebRequest.Delete(url))
        {
            req.SetRequestHeader("Authorization", "Bearer demo-token");
            yield return req.SendWebRequest();
#if UNITY_2020_1_OR_NEWER
            if (req.result == UnityWebRequest.Result.Success)
#else
            if (!req.isNetworkError && !req.isHttpError)
#endif
            {
                Debug.Log($"RemoveItem: {req.downloadHandler.text}");
                onComplete?.Invoke(req.downloadHandler.text);
            }
            else
            {
                Debug.LogError($"RemoveItem failed: {req.error} | {req.downloadHandler.text}");
                onComplete?.Invoke(null);
            }
        }
    }

    [System.Serializable]
    public class ItemPayload
    {
        public string id;
        public string name;
        public int qty = 1;
    }
}

