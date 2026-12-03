# InformationLinkParameterCreateReferencedParameter Method (Guid, String, Object)

| InformationLinkParameterCreateReferencedParameter Method (Guid, String, Object) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a newInformationLinkParameterthat represents a local parameter defined in the specified procedure element.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static InformationLinkParameter CreateReferencedParameter( Guid elementId, string parameterId, Object[] values )
```

##### Parameters
elementIdType:SystemGuidThe element id.parameterIdType:SystemStringThe parameter id.valuesType:SystemObjectThe values.
##### Return Value
Type:[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)A newInformationLinkParameter.
## Remarks

---
The data type is derived from the values type ofvalues.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[InformationLinkParameter Class](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)CreateReferencedParameter Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)