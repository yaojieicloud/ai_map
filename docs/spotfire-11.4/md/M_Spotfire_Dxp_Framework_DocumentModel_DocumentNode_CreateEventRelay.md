# DocumentNodeCreateEventRelay Method (PropertyName, StatelessDependencyDeclarer)

| DocumentNodeCreateEventRelay Method (PropertyName, StatelessDependencyDeclarer) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates an event relay. An event relay is a property in the document model 

            which propagates event.

            

            An event is raised for the event relay whenever when the trigger returned by the 

            specifieddependencyDeclarerfires.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void CreateEventRelay( PropertyName propertyName, StatelessDependencyDeclarer dependencyDeclarer )
```

##### Parameters
propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The name of the property.dependencyDeclarerType:[Spotfire.Dxp.Framework.DocumentModelStatelessDependencyDeclarer](T_Spotfire_Dxp_Framework_DocumentModel_StatelessDependencyDeclarer.md)A delegate that declares the properties that the created event relay depends on.
## Remarks

---
This method is the same as calling[CreateEventRelay(PropertyName, StatelessDependencyDeclarer, EventRelayMode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateEventRelay_1.md)and passing[PropagateEventsInAffectedViews](T_Spotfire_Dxp_Framework_DocumentModel_EventRelayMode.md)as the event relay mode.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)CreateEventRelay Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)