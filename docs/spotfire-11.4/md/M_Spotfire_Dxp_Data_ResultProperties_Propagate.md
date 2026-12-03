# ResultPropertiesPropagate Method

| ResultPropertiesPropagate Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Create a new collection of result properties where all the 

            correct properties are forwarded.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ResultProperties Class](T_Spotfire_Dxp_Data_ResultProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)