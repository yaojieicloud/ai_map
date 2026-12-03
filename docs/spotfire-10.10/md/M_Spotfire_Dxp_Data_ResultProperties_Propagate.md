# ResultPropertiesPropagate Method

| ResultPropertiesPropagate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Create a new collection of result properties where all the 

            correct properties are forwarded.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ResultProperties Class](T_Spotfire_Dxp_Data_ResultProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)