# InformationLinkParameterCreateReferencedParameter Method (Guid, String, Object)

| InformationLinkParameterCreateReferencedParameter Method (Guid, String, Object) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a newInformationLinkParameterthat represents a local parameter defined in the specified procedure element.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[InformationLinkParameter Class](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)CreateReferencedParameter Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)