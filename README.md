# BridalMind — помощник по выбору свадебного платья на основе искусственного интеллекта

Помощник по выбору свадебного платья на основе искусственного интеллекта, созданный с использованием технологии Retrieval-Augmented Generation (RAG), многоязычного семантического поиска, векторной индексации FAISS и больших языковых моделей.

## Обзор проекта

BridalMind — это интеллектуальный помощник, который отвечает на вопросы о каталогах свадебных платьев.

Пользователи могут задавать вопросы о ценах на платья, коллекциях, описаниях и доступных аксессуарах. Система извлекает релевантную информацию из каталога и генерирует контекстно-зависимые ответы с помощью большой языковой модели.

Приложение имеет диалоговый интерфейс, созданный с помощью Gradio.

## Скриншоты приложения

### Основной интерфейс
![BridalMind Main Interface](screenshots/main_interface.png)

### Пример диалога
![BridalMind Example Conversation](screenshots/example_conversation.png)

## Ключевые особенности

- Извлечение текста из PDF-каталогов с помощью pdfplumber.
- Создание и предварительная обработка структурированных наборов данных.
- Многоязычный семантический поиск с использованием Sentence Transformers.
- Векторная база данных FAISS для эффективного поиска по сходству.
- Ответы на вопросы с помощью большой языковой модели и Groq API.
- Интеграция памяти диалогов с помощью Mem0.
- Указание источника сгенерированных ответов.
- Интерактивный веб-интерфейс, созданный с помощью Gradio.

## Технологический стек

| Категория | Технологии |
|---|---|
| Язык | Python |
| Обработка данных | Pandas, JSON, pdfplumber |
| Вложения | Sentence Transformers |
| Векторный поиск | FAISS |
| LLM | Groq API, GPT-OSS-20B |
| Память | Mem0 |
| Интерфейс | Gradio |
| Окружение | python-dotenv |

## Архитектура проекта

```text
BridalMind/
├── app/
│   └── demo.py
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
├── models/
│   ├── chunks.pkl
│   └── dress_index.faiss
├── src/
│   └── data_processing/
│       ├── parsing.py
│       ├── parsing_catalog.py
│       ├── parsing2.py
│       └── validate_dataset.py
├── build_index.py
├── rag.py
├── vector_search.py
├── requirements.txt
├── .env.example
└── README.md
```

## Конвейер RAG

1. Извлечение текста из PDF-каталогов.
2. Анализ и предварительная обработка информации из каталогов.
3. Преобразование записей о платьях в текстовые фрагменты.
4. Создание многоязычных эмбеддингов.
5. Создание векторного индекса FAISS.
6. Поиск релевантных записей из каталогов по запросам пользователей.
7. Генерация ответов с помощью большой языковой модели.
8. Возврат ответов с указанием источника.

## Установка

Клонируйте репозиторий:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd BridalMind
```

Создайте виртуальное окружение:

```bash
python -m venv .venv
```

Активируйте его:

```bash
# Windows
.venv\Scripts\activate
```

Установите зависимости:

```bash
pip install -r requirements.txt
```

Создайте файл `.env` на основе `.env.example` и добавьте свои учетные данные для доступа к API:

```env
GROQ_API_KEY=ваш_ключ_API_Groq
MEM0_API_KEY=ваш_ключ_API_Mem0
```

## Запуск приложения

Создайте векторный индекс:

```bash
python build_index.py
```

Запустите приложение Gradio:

```bash
python app/demo.py
```

## Примеры вопросов

- Сколько стоит свадебное платье Elettra?
- Какие платья относятся к коллекции Delizia?
- Какие платья имеют корсетную конструкцию?
- Какие аксессуары подходят к этому платью?

## Ограничения

- Ответы ограничены информацией, доступной в обработанном каталоге.
- Качество ответов зависит от точности извлечения и поиска данных в каталоге.
- Для сохранения памяти Mem0 может потребоваться дополнительная настройка поставщика LLM.

## Будущие улучшения

- Повышение качества поиска и ранжирования.
- Добавление автоматизированных метрик оценки RAG.
- Реализовать рекомендации по выбору одежды на основе диалоговых предпочтений. 
- Добавить многоязычную оценку запросов. 
- Разместить приложение на общедоступной хостинговой платформе. 



Разработано в рамках портфолио по искусственному интеллекту и машинному обучению.


# BridalMind — AI Wedding Dress Assistant

An AI-powered wedding dress assistant built with Retrieval-Augmented Generation (RAG), multilingual semantic search, FAISS vector indexing, and Large Language Models.

## Project Overview

BridalMind is an intelligent assistant designed to answer questions about wedding dress catalogues.

Users can ask questions about dress prices, collections, descriptions, and available accessories. The system retrieves relevant catalogue information and generates context-aware answers using an LLM.

The application provides a conversational interface built with Gradio.
## Application Screenshots

### Main Interface
![BridalMind Main Interface](screenshots/main_interface.png)

### Example Conversation
![BridalMind Example Conversation](screenshots/example_conversation.png)

## Key Features

- PDF catalogue text extraction using pdfplumber.
- Structured dataset creation and preprocessing.
- Multilingual semantic search using Sentence Transformers.
- FAISS vector database for efficient similarity search.
- LLM-powered question answering using Groq API.
- Conversation memory integration using Mem0.
- Source attribution for generated answers.
- Interactive web interface built with Gradio.

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Data Processing | Pandas, JSON, pdfplumber |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| LLM | Groq API, GPT-OSS-20B |
| Memory | Mem0 |
| Interface | Gradio |
| Environment | python-dotenv |

## Project Architecture

```text
BridalMind/
├── app/
│   └── demo.py
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
├── models/
│   ├── chunks.pkl
│   └── dress_index.faiss
├── src/
│   └── data_processing/
│       ├── parsing.py
│       ├── parsing_catalog.py
│       ├── parsing2.py
│       └── validate_dataset.py
├── build_index.py
├── rag.py
├── vector_search.py
├── requirements.txt
├── .env.example
└── README.md
```

## RAG Pipeline

1. Extract text from PDF catalogues.
2. Parse and preprocess catalogue information.
3. Convert dress records into text chunks.
4. Generate multilingual embeddings.
5. Build a FAISS vector index.
6. Retrieve relevant catalogue records for user queries.
7. Generate answers using an LLM.
8. Return answers with source information.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd BridalMind
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

```bash
# Windows
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file based on `.env.example` and add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key
MEM0_API_KEY=your_mem0_api_key
```

## Running the Application

Build the vector index:

```bash
python build_index.py
```

Launch the Gradio application:

```bash
python app/demo.py
```

## Example Questions

- How much does the Elettra wedding dress cost?
- Which dresses belong to the Delizia collection?
- Which dresses have a corset structure?
- What accessories are available for this dress?

## Limitations

- Answers are limited to information available in the processed catalogue.
- Response quality depends on catalogue extraction and retrieval accuracy.
- Mem0 memory-saving functionality may require an additional LLM provider configuration.

## Future Improvements

- Improve retrieval quality and ranking.
- Add automated RAG evaluation metrics.
- Implement conversational preference-based dress recommendations.
- Add multilingual query evaluation.
- Deploy the application to a public hosting platform.

## Author

Developed as an AI/ML portfolio project.