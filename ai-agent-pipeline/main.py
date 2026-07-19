from utils.load_file import write_json, write_md, read_md, read_json

# print("---- 0 ----")
# from agents.requirements_agent import requirements_agent
# write_json("outputs/step_00_requirements.json", requirements_agent.run(read_md("inputs/user_request_raw.txt")))
#
# print("---- 1 ----")
# from agents.architecture_agent import architecture_agent
# write_md("outputs/step_01_high_level_design.md", architecture_agent.run(str(read_json("outputs/step_00_requirements.json"))))
#
# print("---- 2a ----")
# from agents.database_schema_agent import database_schema_agent, user_msg_2a
# write_md("outputs/step_02a_database_schema.md", database_schema_agent.run(user_msg_2a))
#
# print("---- 2b ----")
# from agents.api_specification_agent import user_msg_2b, api_specification_agent
# write_md("outputs/step_02b_api_specification.md", api_specification_agent.run(user_msg_2b))

# print("---- 2c ----")
# from agents.business_logic_agent import user_msg_2c, business_logic_agent
# write_md("outputs/step_02c_business_logic.md", business_logic_agent.run(user_msg_2c))

print("---- 3 ----")
from agents.risk_auditor_agent import risk_auditor_agent, user_msg_3
write_md("outputs/step_03_risk_report.md", risk_auditor_agent.run(user_msg_3))

print("---- 4 ----")
from agents.test_planner_agent import test_planner_agent, user_msg_4
write_md("outputs/step_04_test_plan.md", test_planner_agent.run(user_msg_4))

print("---- 5 ----")
from agents.final_package_agent import user_msg_5, final_package_agent
write_md("outputs/step_05_final_package.md", final_package_agent.run(user_msg_5))

