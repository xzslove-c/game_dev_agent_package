using UnityEngine;

public class CollectibleItem : MonoBehaviour
{
    public int value = 1;
    public string itemName = "LightShard";

    void OnTriggerEnter2D(Collider2D other)
    {
        if (!other.CompareTag("Player")) return;

        GameManager.Instance?.AddCollectible(value);
        Destroy(gameObject);
    }
}