# DataFlowBuilderAddTransformation Method

| DataFlowBuilderAddTransformation Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)to the flow.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFlowBuilder Class](T_Spotfire_Dxp_Data_DataFlowBuilder.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)