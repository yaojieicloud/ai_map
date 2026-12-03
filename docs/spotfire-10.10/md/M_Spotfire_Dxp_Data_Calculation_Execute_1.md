# CalculationExecute Method (CalculationExecutionPromptMode)

| CalculationExecute Method (CalculationExecutionPromptMode) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Execute the calculation. If the results exists they will updated - otherwise they will be created.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract bool Execute( CalculationExecutionPromptMode promptMode )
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Calculation Class](T_Spotfire_Dxp_Data_Calculation.md)Execute Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)