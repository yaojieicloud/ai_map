# CalculationTSettings, TResultsExecute Method (CalculationExecutionPromptMode)

| CalculationTSettings, TResultsExecute Method (CalculationExecutionPromptMode) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Execute the calculation. If the results exists they will updated - otherwise they will be created.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public override bool Execute( CalculationExecutionPromptMode promptMode )
```

##### Parameters
promptModeType:[Spotfire.Dxp.DataCalculationExecutionPromptMode](T_Spotfire_Dxp_Data_CalculationExecutionPromptMode.md)Determines if the calculation tries to prompt the user for settings. For prompting to be successful

            a view needs to have been registered in the[ViewRegistry](T_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry.md)together with the implementation of CalculationSettings. 

            If CalculationExecutionPromptMode.Never is used the CalculationSettings needs to have been set up so that the 

            calculation can run.
##### Return Value
Type:BooleanTrue if the execution was successfully performed;

            otherwise false.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationTSettings, TResults Class](T_Spotfire_Dxp_Application_Calculations_Calculation_2.md)Execute Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)