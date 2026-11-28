# /nodes/{node}/certificates

### GET `/nodes/{node}/certificates`

**Node index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/certificates/acme`

**ACME index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/certificates/acme/certificate`

**Order a new certificate from ACME-compatible CA.**

**Parameters:**

- **force** (`boolean`, optional): Overwrite existing custom certificate.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### PUT `/nodes/{node}/certificates/acme/certificate`

**Renew existing certificate from CA.**

**Parameters:**

- **force** (`boolean`, optional): Force renewal even if expiry is more than 30 days away.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### DELETE `/nodes/{node}/certificates/acme/certificate`

**Revoke existing certificate from CA.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### GET `/nodes/{node}/certificates/info`

**Get information about node's certificates.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/certificates/custom`

**Upload or update custom certificate chain and key.**

**Parameters:**

- **certificates** (`string`, format: `pem-certificate-chain`, required): PEM encoded certificate (chain).
- **force** (`boolean`, optional): Overwrite existing custom or ACME certificate files.
  - Default: `0`
- **key** (`string`, format: `pem-string`, optional): PEM encoded private key.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **restart** (`boolean`, optional): Restart pveproxy.
  - Default: `0`

**Returns:** `object`

- **filename** (`string`, optional): No description
- **fingerprint** (`string`, optional): Certificate SHA 256 fingerprint.
  - Pattern: `([A-Fa-f0-9]{2}:){31}[A-Fa-f0-9]{2}`
- **issuer** (`string`, optional): Certificate issuer name.
- **notafter** (`integer`, optional): Certificate's notAfter timestamp (UNIX epoch).
- **notbefore** (`integer`, optional): Certificate's notBefore timestamp (UNIX epoch).
- **pem** (`string`, format: `pem-certificate`, optional): Certificate in PEM format
- **public-key-bits** (`integer`, optional): Certificate's public key size
- **public-key-type** (`string`, optional): Certificate's public key algorithm
- **san** (`array`, optional): List of Certificate's SubjectAlternativeName entries.
- **subject** (`string`, optional): Certificate subject name.

---

### DELETE `/nodes/{node}/certificates/custom`

**DELETE custom certificate chain and key.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **restart** (`boolean`, optional): Restart pveproxy.
  - Default: `0`

---
