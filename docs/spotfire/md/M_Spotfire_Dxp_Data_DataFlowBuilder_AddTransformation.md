# DataFlowBuilderAddTransformation Method

| DataFlowBuilderAddTransformation Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)to the flow.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int AddTransformation( DataTransformation transformation )
```

##### Parameters
transformationType:[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)The transformation to add.
##### Return Value
Type:Int32The index of the added transformation.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thetransformationis null. |

## Remarks

---
This transformation will be executed after all the previously added transformations.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFlowBuilder Class](T_Spotfire_Dxp_Data_DataFlowBuilder.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)