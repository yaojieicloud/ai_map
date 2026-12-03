# INodeContextGetServiceT Method

| INodeContextGetServiceT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the service object of the specified type.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
T GetService<T>() where T : class
```

##### Type Parameters
TThe type of the service object to get.
##### Return Value
Type:TAn object of typeT, ornullif no service of typeTwas found.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[INodeContext Interface](T_Spotfire_Dxp_Framework_DocumentModel_INodeContext.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)