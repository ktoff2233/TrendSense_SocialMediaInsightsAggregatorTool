import unittest
from unittest import TestCase
from unittest.mock import patch
import os
from large_language_models.text_analysis import AIModel, default_system_instructions, default_model_max_tokens, default_model_temperature, default_top_p, default_top_k

class TestAIModel(TestCase):

    def test_model_initialization(self):
        os.environ["GEMINI_API_KEY"] = "fake_api_key"
        model = AIModel()
        self.assertIsNotNone(model.client)
        self.assertEqual(model.system_instruction, default_system_instructions)
        self.assertEqual(model.model_max_tokens, default_model_max_tokens)
        self.assertEqual(model.temperature, default_model_temperature)
        self.assertEqual(model.top_p, default_top_p)
        self.assertEqual(model.top_k, default_top_k)

    @patch("google.genai.Client")
    def test_generate_content_analysis(self, MockGenAIClient):
        mock_client_instance = MockGenAIClient.return_value
        mock_client_instance.models.generate_content.return_value.text = "Mock Response"

        model = AIModel()
        response = model.generate_content_analysis("Analyze this content.")

        self.assertEqual(response, "Mock Response")


    @patch("google.genai.Client")
    def test_no_content_analysis(self, MockGenAIClient):
        mock_client_instance = MockGenAIClient.return_value
        model = AIModel()


        with self.assertRaises(ValueError) as cm:
            model.generate_content_analysis("")


        self.assertEqual(str(cm.exception), "Please enter a valid prompt!")

    @patch("google.genai.Client")
    def test_logging(self,MockGenAIClient):
        model = AIModel()
        mock_client_instance = MockGenAIClient.return_value
        mock_client_instance.models.generate_content.return_value.text = "Mock Response"

        response = model.generate_content_analysis("Analyze this content.", log=True)


        files = os.listdir("output")
        assert len(files) > 0


        with open(f"output/{files[-1]}", "r") as f:
            content = f.read()
            assert response in content

    def test_model_temperature_output_variations(self):
        model1 = AIModel(temperature=0.9)
        model2 = AIModel(temperature=0.1)

        assert model1.temperature != model2.temperature
    def test_model_top_p_output_variations(self):
        model1 = AIModel(top_p=0.9)
        model2 = AIModel(top_p=0.1)

        assert model1.top_p != model2.top_p
    def test_model_top_k_output_variations(self):
        model1 = AIModel(top_k=100)
        model2 = AIModel(top_k=20)

        assert model1.top_k != model2.top_k

# if __name__ == '__main__':
#     unittest.main()
