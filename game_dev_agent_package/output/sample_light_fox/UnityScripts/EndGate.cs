using UnityEngine;

public class EndGate : MonoBehaviour
{
    void OnTriggerEnter2D(Collider2D other)
    {
        if (!other.CompareTag("Player")) return;

        if (GameManager.Instance != null && GameManager.Instance.CanWin())
        {
            GameManager.Instance.WinGame();
        }
        else
        {
            Debug.Log("Need more LightShards before entering the gate.");
        }
    }
}