import Button from "components/Button";
import IconError from "components/IconError";

export default {
  component: IconError
};

export const basic = () => <IconError messageId="nholuongut" />;

export const withButton = () => (
  <IconError messageId="nholuongut">
    <Button color="primary" messageId="nholuongut" size="large" />
  </IconError>
);
