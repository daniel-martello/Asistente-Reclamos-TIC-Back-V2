from agents import Agent, InputGuardrail, GuardrailFunctionOutput, Runner, handoff
from agents.exceptions import InputGuardrailTripwireTriggered

# from ai.agents.analize_bills import analize_bills_agent
from ai.guardrails.bills_guardrail import file_contains_images
from ai.outputs.file_contains_images import FileContainsImages
import asyncio
from openai import OpenAI
client = OpenAI()


# # I need to add the agt parameter to the guardrail function even if I don't use it for not to brake
# async def check_for_images_in_file(ctx, agt, input_data):
#     result = await Runner.run(file_contains_images, input_data, context=ctx.context)
#     final_output = result.final_output_as(FileContainsImages)
#     return GuardrailFunctionOutput(
#         output_info=final_output,
#         tripwire_triggered=not final_output.does_file_contain_images,
#     )
#
#
#
# pdf_agent_reader = Agent(
#     name="Base Agent",
#     handoff_description="Specialist agent for grabbing information from pdfs",
#     instructions="You are an agent that will receive a pdf file that contains information about a complaint "
#                  ". You need to analyze the information, grab the important points and make a summary in spanish.",
# )
#
# triage2_agent = Agent(
#     name="Bill analyzer agent",
#     instructions="You are an agent that will receive text extracted from a PDF file related to a bill "
#                  "You need to analyze the information, grab the important points and make a summary in spanish. ",
# )
#
#
#
# triage_agent = Agent(
#     name='Triage agent',
#     instructions="You determine which agent to use based on the type of file attached to the question",
#     handoffs=[analize_bills_agent, pdf_agent_reader],
#     input_guardrails=[
#         InputGuardrail(guardrail_function=check_for_images_in_file),
#     ],
# )
#
#
#
# async def makeRun(text, file_ids):
#     results = []
#
#     for file_id in file_ids:
#         input_data = [
#             {
#                 "role": "user",
#                 "content": [{"type": "input_file", "file_id": file_id}],
#
#             }
#         ]
#         try:
#             guardrail_result = await Runner.run(pdf_agent_reader, input_data)
#             results.append(guardrail_result.final_output_as(str))
#         except InputGuardrailTripwireTriggered as e:
#             # In this case it's because the file contains the images
#             pages = convert_from_path('local_copy.pdf', dpi=600)
#             all_text = ""
#             for page_num, page in enumerate(pages, start=1):
#                 text = pytesseract.image_to_string(page, lang="spa")
#                 all_text += f"\n--- Page {page_num} ---\n{text}"
#
#             analysis_input = [
#                 {
#                     "role": "user",
#                     "content": [{"type": "input_text", "text": all_text}],
#                 }
#             ]
#             result = await Runner.run(triage2_agent, analysis_input)
#             results.append("Extracted data from the bill provided:" + result.final_output_as(str))
#
#     summary_input = [
#         {
#             "role": "user",
#             "content": "Summarize the following results:\n" + "\n\n".join(results),
#         }
#     ]
#
#     summary_result = await Runner.run(summary_agent, summary_input)
#     final_summary = summary_result.final_output_as(str)
#
#     print(final_summary)
#
#
# async def agent_run(text, file_ids):
#
#
#
#
#     summary_result = await Runner.run(summary_agent, summary_input)
#     final_summary = summary_result.final_output_as(str)
#
#     print(final_summary)



# Help me create a function that makes an api call to the gpt api without agents the typical request
    # Example: Create an Assistant with the vector store
assistant = client.beta.assistants.create(
    name="My File Search Assistant",
    instructions="You are an assistant that answers questions based on the provided files.",
    model="gpt-4o",
    tools=[{"type": "file_search"}],
    tool_resources={
        "file_search": {
            "vector_store_ids": ['vs_68d4613fa8e081919f16b2e1c2e0b996']
        }
    }
)

# Example: Create a Thread
thread = client.beta.threads.create()

# Example: Add a message to the Thread
client.beta.threads.messages.create(
    thread_id=thread.id,
    role="user",
    content="I am going to provide you a summary about a complaint a user made. Search in the vector store "
            "which laws can apply to this complaint. You should be clear and should explain why do these laws apply. "
            "Answer in spanish. Here is the summary: "
            "Summary:"
            "La usuaria Liliana Patricia Lombardero, DNI 20734802, titular de la línea telefónica fija número 2234817540 y cliente de Telefónica de Argentina S.A. (Nº cliente: 140017122), ha presentado un reclamo formal ante el Ente Nacional de Comunicaciones (ENACOM) por problemas con el servicio de telefonía fija. El expediente de referencia es EX-2021-42237851--APN-AAYRR#ENACOM, iniciado el 12/05/2021. La gestión fue realizada como titular del servicio, manifestando como principal inconveniente la ausencia total de servicio desde el 18 de febrero de 2021, a raíz de robos de cables en la zona, lo cual fue confirmado tras un reclamo previo efectuado por la usuaria ante la empresa prestadora mediante vía telefónica (sin solución transcurridos más de 10 días hábiles)."

"La denuncia fue realizada a través del formulario oficial de reclamos por servicios TIC, enfatizando que ENACOM actúa como segunda instancia y que previamente se ha realizado la gestión correspondiente con la prestadora, sin obtener resolución. No se consignaron reclamos por facturación o gestiones administrativas, sino específicamente por problemas técnicos (sin servicio). La usuaria reside en Mar del Plata, partido de General Pueyrredón, provincia de Buenos Aires."

"Con respecto a la solicitud de documentación respaldatoria, en la información brindada y en los archivos analizados no se observa ninguna foto de una factura electrónica adjunta u otro comprobante específico que respalde la denuncia. Toda la documentación registrada corresponde a formularios, carátulas y detalles del proceso de reclamo, sin anexos fotográficos ni copias digitalizadas de facturas."

"En síntesis, el reclamo presentado tiene base en la falta prolongada de servicio telefónico fijo por causa de robo de cables, con antecedentes debidamente registrados ante la empresa Telefónica de Argentina y la posterior elevación a ENACOM. No se detecta evidencia de documentación fotográfica o factura electrónica en respaldo a la denuncia según los archivos suministrados hasta el momento. Si necesita analizar algún otro documento o adjuntar fotos de facturas para complementar el reclamo, por favor hágalas llegar."

)



# Run the async function properly
if __name__ == "__main__":
    run = client.beta.threads.runs.create_and_poll(
        thread_id=thread.id,
        assistant_id=assistant.id
    )

    if run.status == "completed":
        messages = client.beta.threads.messages.list(thread_id=thread.id)
        answer = messages.data[0].content[0].text.value
        print(answer)

    # asyncio.run(summaryRun('', ['file-4KvP9ifJqoeVS6Qq46gaTP', 'file-TCpRyw1EDexTzCNEnwmxLE',
    #                          'file-MWqdfBWN2GojKGRc3Wd8KE']))
