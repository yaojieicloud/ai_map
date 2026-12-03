# DataFunctionDefinitionIsApprovedByCurrentUser Property

| DataFunctionDefinitionIsApprovedByCurrentUser Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value indicating whether this data function is approved by the current Windows user.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool IsApprovedByCurrentUser { get; }
```

##### Property Value
Type:Boolean
## Remarks

---

The approval information is associated with the current Windows user. The user concept defined by the Spotfire system is not involved.

This property only works correctly in Spotfire Analyst and other Windows desktop versions of Spotfire. When called in a server side version of Spotfire, like the Web Player or Automation Services, it will always return false.

When this property returns true, this data function instance will be allowed to execute. Note that when this property returns false it might still be trusted in the Spotfire Library and thereby be allowed to execute.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[DataFunctionDefinition Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)[DataFunctionDefinitionWithApprovalByCurrentUserRevoked](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_WithApprovalByCurrentUserRevoked.md)