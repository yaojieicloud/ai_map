# DocumentNodeCreateRuntimeConstantT Method

| DocumentNodeCreateRuntimeConstantT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a runtime constant. A runtime constant is a property in the document model 

            whose value is computed once when first accessed. The value is then disposed

            along with the[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected void CreateRuntimeConstant<T>( out RuntimeConstant<T> field, PropertyComputer<T> factoryMethod )
```

##### Parameters
fieldType:[Spotfire.Dxp.Framework.DocumentModelRuntimeConstant](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeConstant_1.md)TThe field that the[RuntimeConstantT](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeConstant_1.md)will be assigned to. This shall be areadonlyfield.factoryMethodType:[Spotfire.Dxp.Framework.DocumentModelPropertyComputer](T_Spotfire_Dxp_Framework_DocumentModel_PropertyComputer_1.md)TA delegate that creates the value of the runtime constant.
##### Type Parameters
TThe type of the runtime constant.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)