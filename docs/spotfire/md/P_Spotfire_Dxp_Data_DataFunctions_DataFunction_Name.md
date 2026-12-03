# DataFunctionName Property

| DataFunctionName Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the name of the function.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string Name { get; set; }
```

##### Property Value
Type:String
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the name is null. |
| ArgumentException | Thrown if the name of the function is not valid. |

## Remarks

---
The name has to be unique in the[DataFunctionCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)