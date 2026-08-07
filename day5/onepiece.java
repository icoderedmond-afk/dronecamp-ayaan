/* ============================
   PLAYER HEALTH + KO
   ============================ */
using UnityEngine;
using System.Collections;

public class PlayerHealth : MonoBehaviour
{
    public int maxHealth = 100;
    public int currentHealth;
    public Animator anim;

    void Start()
    {
        currentHealth = maxHealth;
    }

    public void TakeDamage(int dmg)
    {
        currentHealth -= dmg;
        anim.SetTrigger("Hit");

        if (currentHealth <= 0)
            Die();
    }

    void Die()
    {
        anim.SetTrigger("KO");
        GetComponent<PlayerController>().enabled = false;
        GetComponent<SpecialAttack>().enabled = false;
        GetComponent<Transformation>().enabled = false;
    }
}


/* ============================
   PLAYER CONTROLLER + COMBOS
   ============================ */
public class PlayerController : MonoBehaviour
{
    public float moveSpeed = 6f;
    public float rotateSpeed = 10f;
    public float jumpForce = 7f;

    public Animator anim;
    public Rigidbody rb;

    public Transform attackPoint;
    public float attackRange = 1.2f;
    public int lightDamage = 8;
    public int heavyDamage = 15;

    public LayerMask enemyLayers;

    bool isGrounded = true;

    int comboStep = 0;
    float comboTimer = 0f;
    public float comboResetTime = 0.6f;

    void Update()
    {
        Move();
        Jump();
        ComboAttack();
    }

    void Move()
    {
        float h = Input.GetAxis("Horizontal");
        float v = Input.GetAxis("Vertical");

        Vector3 dir = new Vector3(h, 0, v).normalized;

        if (dir.magnitude >= 0.1f)
        {
            anim.SetBool("Run", true);

            Quaternion targetRot = Quaternion.LookRotation(dir);
            transform.rotation = Quaternion.Lerp(transform.rotation, targetRot, Time.deltaTime * rotateSpeed);

            transform.Translate(dir * moveSpeed * Time.deltaTime, Space.World);
        }
        else
        {
            anim.SetBool("Run", false);
        }
    }

    void Jump()
    {
        if (Input.GetKeyDown(KeyCode.Space) && isGrounded)
        {
            anim.SetTrigger("Jump");
            rb.AddForce(Vector3.up * jumpForce, ForceMode.Impulse);
            isGrounded = false;
        }
    }

    void ComboAttack()
    {
        if (Input.GetMouseButtonDown(0))
        {
            comboStep++;
            comboTimer = comboResetTime;

            if (comboStep == 1)
            {
                anim.SetTrigger("Light1");
                DoDamage(lightDamage);
            }
            else if (comboStep == 2)
            {
                anim.SetTrigger("Light2");
                DoDamage(lightDamage);
            }
            else if (comboStep == 3)
            {
                anim.SetTrigger("Heavy");
                DoDamage(heavyDamage);
            }
            else
            {
                comboStep = 0;
            }
        }

        if (comboTimer > 0)
            comboTimer -= Time.deltaTime;
        else
            comboStep = 0;
    }

    void DoDamage(int dmg)
    {
        Collider[] hitEnemies = Physics.OverlapSphere(attackPoint.position, attackRange, enemyLayers);

        foreach (Collider enemy in hitEnemies)
        {
            enemy.GetComponent<PlayerHealth>().TakeDamage(dmg);
        }
    }

    private void OnCollisionEnter(Collision collision)
    {
        if (collision.gameObject.CompareTag("Ground"))
            isGrounded = true;
    }
}


/* ============================
   SPECIAL ATTACK + KNOCKBACK + HIT PAUSE
   ============================ */
public class SpecialAttack : MonoBehaviour
{
    public Animator anim;
    public Transform attackPoint;
    public float range = 2.5f;
    public int damage = 25;
    public float knockbackForce = 10f;

    public LayerMask enemyLayers;

    public float cooldown = 5f;
    float cooldownTimer = 0f;

    void Update()
    {
        if (cooldownTimer > 0)
            cooldownTimer -= Time.deltaTime;

        if (Input.GetKeyDown(KeyCode.Q) && cooldownTimer <= 0)
        {
            anim.SetTrigger("Special");
            cooldownTimer = cooldown;
            Invoke(nameof(DoSpecialDamage), 0.4f);
        }
    }

    void DoSpecialDamage()
    {
        Collider[] enemies = Physics.OverlapSphere(attackPoint.position, range, enemyLayers);

        foreach (Collider enemy in enemies)
        {
            var hp = enemy.GetComponent<PlayerHealth>();
            hp.TakeDamage(damage);

            Vector3 dir = (enemy.transform.position - transform.position).normalized;
            enemy.GetComponent<Rigidbody>().AddForce(dir * knockbackForce, ForceMode.Impulse);

            StartCoroutine(HitPause(0.08f));
            FindObjectOfType<BattleCamera>().ZoomImpact();
        }
    }

    IEnumerator HitPause(float duration)
    {
        Time.timeScale = 0.1f;
        yield return new WaitForSecondsRealtime(duration);
        Time.timeScale = 1f;
    }
}


/* ============================
   TRANSFORMATION (Gear 5, Asura, etc.)
   ============================ */
public class Transformation : MonoBehaviour
{
    public Animator anim;
    public GameObject baseForm;
    public GameObject transformedForm;

    bool isTransformed = false;

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.T))
        {
            if (!isTransformed)
                TransformUp();
            else
                TransformDown();
        }
    }

    void TransformUp()
    {
        anim.SetTrigger("Transform");
        baseForm.SetActive(false);
        transformedForm.SetActive(true);
        isTransformed = true;
    }

    void TransformDown()
    {
        anim.SetTrigger("Revert");
        transformedForm.SetActive(false);
        baseForm.SetActive(true);
        isTransformed = false;
    }
}


/* ============================
   ANIME CAMERA (Zoom + Follow)
   ============================ */
public class BattleCamera : MonoBehaviour
{
    public Transform p1;
    public Transform p2;

    public float height = 6f;
    public float distance = 8f;

    public float zoomSpeed = 4f;
    public float zoomAmount = 3f;

    float currentZoom = 0f;

    void LateUpdate()
    {
        Vector3 mid = (p1.position + p2.position) / 2f;

        float targetDist = distance - currentZoom;

        transform.position = mid + new Vector3(0, height, -targetDist);
        transform.LookAt(mid);
    }

    public void ZoomImpact()
    {
        StartCoroutine(ZoomRoutine());
    }

    IEnumerator ZoomRoutine()
    {
        currentZoom = zoomAmount;
        yield return new WaitForSeconds(0.15f);
        currentZoom = 0;
    }
}
