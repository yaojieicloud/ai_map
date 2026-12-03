# ResultPropertiesPropagate Method

| ResultPropertiesPropagate Method | Spotfire 15.1 API Reference |
| --- | --- |
Create a new collection of result properties where all the 

            correct properties are forwarded.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ResultProperties Propagate( ImportContext importContext )
```

##### Parameters
importContextType:[Spotfire.Dxp.Data.ImportImportContext](T_Spotfire_Dxp_Data_Import_ImportContext.md)The import context.
##### Return Value
Type:[ResultProperties](T_Spotfire_Dxp_Data_ResultProperties.md)A copy of the properties that should be propagated.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | WhenimportContextis null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ResultProperties Class](T_Spotfire_Dxp_Data_ResultProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)