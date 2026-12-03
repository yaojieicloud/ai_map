# DataFunctionName Property

| DataFunctionName Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the name of the function.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)