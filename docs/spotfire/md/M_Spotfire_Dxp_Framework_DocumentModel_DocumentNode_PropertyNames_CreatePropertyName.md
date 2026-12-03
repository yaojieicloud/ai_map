# DocumentNodePropertyNamesCreatePropertyName Method

| DocumentNodePropertyNamesCreatePropertyName Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a new instance of the[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)class.

            NOTE: This method shall only be called to initialize static readonly members in classes

            that derive from the[DocumentNodePropertyNames](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_PropertyNames.md)class.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected static PropertyName CreatePropertyName( string name )
```

##### Parameters
nameType:SystemStringThe name of the underlying property that is represented by this class. 

            To guarantee that serialzation always works it is crucial that this name 

            is the same as the name of the underlying property.
##### Return Value
Type:[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNodePropertyNames Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_PropertyNames.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)