# ViewRegistry Class

| ViewRegistry Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The ViewRegistry maps model types to view types for a given category of view type.
## Inheritance Hierarchy

---
SystemObjectReadOnlyServiceExtensionRegistrySpotfire.Dxp.Framework.ApplicationModelViewRegistryNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class ViewRegistry : ExtensionRegistry
```

The ViewRegistry type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateView(Type, Object)](M_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry_CreateView.md) | Creates and binds a view object of the specified viewBaseType type to the specified model object. |
|   | [CreateViewT(Object)](M_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry_CreateView__1.md) | Creates and binds a view object of type T to the specified model object. |
|   | [CreateViewT(Object, Type)](M_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry_CreateView__1_1.md) | Creates and binds a view object of type T to the specified model object. The specified modelType is used to determine the type of the specified model object when the view type is looked up. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
A view of a model object is typically used to display the state of the model object and to 

            translate the interaction of the user to manipulations of the model object. Views are registered 

            by overriding the[RegisterViews(AddInViewRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterViews.md)method of the[AddIn](T_Spotfire_Dxp_Application_Extension_AddIn.md)class.
The ViewRegistry offers support for creation of view object given a model object and a view type. When a view object is created, the ViewRegistry passes the model object as an argument to the constructor and thus allows the view object to bind to the model object. The ViewRegistry does not keep track of the view created instances. The ViewRegistry is typically used by view object to create cildren views of model object deeper down in the model structure. For instance, the view object that displays a page in the Windows.Forms view uses the ViewRegistry to create Windows.Forms.Control-views of the visualizations on the page.

The ViewRegistry is available as a service.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)