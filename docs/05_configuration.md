# Справочник конфигурации (`config/config.yml`)

* **`telegram`**: `token` (токен бота), `admin_chat_id` (ID админа без лимитов).
* **`paths`**: `base_dir`, `logs`, `database`, `ssh_keys` (папка с ключами).
* **`servers`**: список хостов. Поле `type` определяет режим:
  * `docker`: проверяет массив `containers` (`name`, `critical`, `log_type`).
  * `pve`: Proxmox VE (требует `api_host`, `api_port: 8006`, `api_user`, список `vms`).
  * `pbs`: Proxmox Backup Server (`api_port: 8007`, `datastore`).
* **`sites`**: HTTP-проверки (`url`, `expected_status`, `timeout`, `critical`).
* **`virtual_machines`**: мониторинг VM по `vmid` и `server_id` (`status`, `resources`, `alerts`).
* **`backup_jobs`**: контроль бэкапов в PBS (`datastore`, `retention_days`, `vms`).
* **`log_monitoring` и `container_log_monitoring`**: поиск паттернов ошибок в файлах и `docker logs` с защитой `alert_cooldown`.
* **`schedule`**: Cron-выражения (`status_check`, `log_check`, `docker_check`, `site_check`, `vm_check`, `backup_check`, `daily_report`, `cleanup`).
* **`alert_config`**: пороги `warning` / `critical` (CPU, RAM, Disk, рестарты контейнеров, возраст бэкапов).
* **`features`**: флаги включения/отключения модулей (`enable_proxmox`, `enable_docker`, `enable_site_check`, `enable_auto_restart` и др.).
