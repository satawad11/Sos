from pydantic_settings import BaseSettings, SettingsConfigDict

DEFAULT_GATEWAY_RELEASES_JSON = (
    '[{"version":"4","url":"https://github.com/satawad11/Sos/releases/download/'
    'gateway-v4/gateway-v4.tar.gz","sha256":"a9720eddebef85a34db55b596b0b2e503e31f557237a2d3bf3f4b4bb207e8625"}]'
)


class Env(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SOS_", env_file=".env", extra="ignore")
    database_url: str = "sqlite:///./sos.db"
    mqtt_host: str = "mosquitto"
    mqtt_port: int = 8883
    mqtt_user: str = "backend"
    mqtt_password: str = ""
    mqtt_tls: bool = True
    mqtt_ca: str = ""
    gw_topic_prefix: str = "as923"   # region topic prefix used by the gateways
    app_id: str = ""              # ChirpStack application id (uuid)
    cs_rest_url: str = "http://chirpstack-rest-api:8090"   # ChirpStack REST proxy (docker network)
    cs_api_key: str = ""          # tenant API key named "provision"
    cs_profile_id: str = ""       # ChirpStack device profile id (SOS-button)
    cs_domain: str = ""           # optional admin web UI of ChirpStack, e.g. lns.dmtc.ac.th (scripts/enable-chirpstack-domain.sh)
    jwt_secret: str = "CHANGE_ME"
    jwt_hours: int = 12
    line_channel_token: str = ""
    line_channel_secret: str = ""
    public_url: str = "https://sos.example.org"
    tz: str = "Asia/Bangkok"
    bootstrap_admin_user: str = "admin"
    bootstrap_admin_password: str = ""
    update_dir: str = "/update"   # shared with the host updater (infra/update ↔ /update); see docs/UPDATE.md
    # JSON list of approved gateway bundles. Example:
    # [{"version":"1.2.0","url":"https://github.com/org/repo/releases/download/gw-1.2.0/gateway.tar.gz","sha256":"..."}]
    gateway_releases_json: str = DEFAULT_GATEWAY_RELEASES_JSON


env = Env()
