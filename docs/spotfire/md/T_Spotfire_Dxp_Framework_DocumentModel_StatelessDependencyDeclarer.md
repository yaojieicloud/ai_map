# StatelessDependencyDeclarer Delegate

| StatelessDependencyDeclarer Delegate | Spotfire 15.1 API Reference |
| --- | --- |
A delegate that declares the dependencies of anEventRelayand[RuntimePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeProperty_1.md)given the document node that

            owns the runtime property or event relay.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public delegate Trigger StatelessDependencyDeclarer( DocumentNode documentNode )
```

##### Parameters
documentNodeType:[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)
##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)
## Remarks

---
The delegate shall be declared as a static field that references a static method.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)