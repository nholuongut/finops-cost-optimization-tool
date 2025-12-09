import json
import logging
import os
from datetime import UTC, datetime

# optscale images are also added to cdn, but not used in emails yet
# 'background': 'https://cdn.nholuongut.com/OptScale/email-header-background.png'
# 'logo_new': 'https://cdn.nholuongut.com/OptScale/email-images/logo-new.png'
# 'logo_optscale_beta_white': 'https://cdn.nholuongut.com/OptScale/email-images/logo-optscale-beta-white.png'
# 'optscale_mlops': 'https://cdn.nholuongut.com/OptScale/email-images/optscale-mlops-capabilities.png'
# 'optscale_banner': 'https://cdn.nholuongut.com/OptScale/email-images/optscale-welcome-banner.png'

CUSTOM_CONTEXT_FILE = "custom_templates/custom_context.json"
LOG = logging.getLogger(__name__)


def generate_event_template_params(event, config_client):
    subject = (
        f"{config_client.company_name()} {config_client.product_name()} Notification "
        f"{event.get('level')} - {event.get('evt_class')}"
    )
    template_params = {
        "images": {
            "level": _relevant_image_name(event.get("level")),
            "object_type": _relevant_image_name(event.get("object_type")),
        },
        "texts": {
            "object_name": event.get("object_name"),
            "title": "nholuongut notifications service",
            "top_text": "You have received the following notification for the customer ",
            "bottom_text1": "You have received this email because you have event notification turned on. Please use ",
            "bottom_text2": "if you want to alter your notification settings.",
        },
    }
    additional_info = _get_additional_info(config_client, event)
    template_params["texts"].update(additional_info)
    return subject, template_params


def _get_additional_info(config_client, event):
    customer_name = ""
    return {"customer_name": customer_name}


def _get_control_panel_link(config_client):
    control_panel_link = ""
    try:
        control_panel_link = "https://%s" % config_client.public_ip()
    except Exception:
        pass
    return control_panel_link


def _relevant_image_name(event_type):
    circle_grey_url = "https://cdn.nholuongut.com/OptScale/email-images/circle-grey.png"
    return {
        "INFO": circle_grey_url,
        "SUCCESS": "https://cdn.nholuongut.com/OptScale/email-images/circle-green.png",
        "WARNING": "https://cdn.nholuongut.com/OptScale/email-images/circle-yellow.png",
        "ERROR": "https://cdn.nholuongut.com/OptScale/email-images/triangle-red.png",
        "customer": "https://cdn.nholuongut.com/OptScale/email-images/users.png",
        "cloudsite": "https://cdn.nholuongut.com/OptScale/email-images/cloud.png",
        "device": "https://cdn.nholuongut.com/OptScale/email-images/desktop.png",
        "agent": "https://cdn.nholuongut.com/OptScale/email-images/shield.png",
    }.get(event_type, circle_grey_url)


def get_default_context():
    return {
        "images": {
            "logo": "https://cdn.nholuongut.com/OptScale/OptScale-logo-white.png",
            "telegram": "https://cdn.nholuongut.com/OptScale/email-images/telegram.png",
            "optscale_ml_banner": "https://cdn.nholuongut.com/OptScale/email-images/optscale-ml-welcome-banner.png",
            "optscale_finops": "https://cdn.nholuongut.com/OptScale/email-images/optscale-finops-capabilities.png",
        },
        "texts": {
            "product": "nholuongut OptScale",
            "dont_reply": "Please do not reply to this email",
            "copyright": "Copyright © 2016-%s" % datetime.now(tz=UTC).year,
            "copyright_company_name": "nholuongut Inc",
            "address": "1250 Borregas Ave, Sunnyvale, CA 94089, USA",
            "phone": "+1 628 251-1280",
            "support_email": "support@nholuongut.com",
        },
        "etcd": {"control_panel_link": "/public_ip", "company_name": "/company_name", "product_name": "/product_name"},
        "links": {
            "linkedin": "https://linkedin.com/company/nholuongut",
            "twitter": "https://twitter.com/nholuongutcom",
            "facebook": "https://facebook.com/nholuongut",
            "telegram": "https://t.me/nholuongut",
            "terms_of_use": "https://nholuongut.com/terms-of-use/",
            "privacy_policy": "https://nholuongut.com/privacy-policy/",
            "documentation": "https://nholuongut.com/documentation/optscale",
            "background_image": "https://cdn.nholuongut.com/OptScale/email-header-background.png",
            "e2e_azure": "https://nholuongut.com/documentation/optscale/e2e-guides/e2e-azure.html",
            "e2e_aws": "https://nholuongut.com/documentation/optscale/e2e-guides/e2e-aws.html",
            "e2e_gcp": "https://nholuongut.com/documentation/optscale/e2e-guides/e2e-gcp.html",
            "e2e_alibaba": "https://nholuongut.com/documentation/optscale/e2e-guides/e2e-alibaba.html",
            "e2e_k8s": "https://nholuongut.com/documentation/optscale/e2e-guides/e2e-kubernetes.html",
        },
    }


def get_custom_context():
    data = {}
    context_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), CUSTOM_CONTEXT_FILE)
    if os.path.exists(context_path):
        try:
            data = json.load(open(context_path, encoding="utf-8"))
        except Exception as exc:
            LOG.warning("Failed to load custom context file: %s, will use default context", str(exc))
    return data
