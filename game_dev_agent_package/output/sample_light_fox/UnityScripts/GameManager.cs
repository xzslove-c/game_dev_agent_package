using UnityEngine;
using UnityEngine.SceneManagement;

public class GameManager : MonoBehaviour
{
    public static GameManager Instance { get; private set; }

    [Header("Player State")]
    public int playerHealth = 3;
    public int collectibleCount = 0;
    public int requiredCollectibles = 3;

    [Header("Respawn")]
    public Transform player;
    public Transform respawnPoint;

    [Header("Game State")]
    public bool isGameWon = false;

    void Awake()
    {
        if (Instance != null && Instance != this)
        {
            Destroy(gameObject);
            return;
        }

        Instance = this;
    }

    public void AddCollectible(int amount)
    {
        collectibleCount += amount;
        Debug.Log("Collectibles: " + collectibleCount + "/" + requiredCollectibles);

        if (collectibleCount >= requiredCollectibles)
        {
            Debug.Log("End gate unlocked!");
        }
    }

    public void DamagePlayer(int amount)
    {
        playerHealth -= amount;
        Debug.Log("Player health: " + playerHealth);

        if (playerHealth <= 0)
        {
            RespawnPlayer();
        }
    }

    public bool CanWin()
    {
        return collectibleCount >= requiredCollectibles;
    }

    public void WinGame()
    {
        if (!CanWin()) return;

        isGameWon = true;
        Debug.Log("You win!");
    }

    public void RespawnPlayer()
    {
        playerHealth = 3;

        if (player != null && respawnPoint != null)
        {
            player.position = respawnPoint.position;
        }
        else
        {
            SceneManager.LoadScene(SceneManager.GetActiveScene().buildIndex);
        }
    }
}