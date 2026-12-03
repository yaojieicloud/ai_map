# DragDropHelperDoDragDropWithImage Method

| DragDropHelperDoDragDropWithImage Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Performs drag and drop while displaying a provided image that is moved with the cursor.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static DragDropEffects DoDragDropWithImage( Control sourceControl, IDataObject dataObject, DragDropEffects allowedEffects, Image image, Point hotSpot, float opacity )
```

##### Parameters
sourceControlType:System.Windows.FormsControlThe control that initiates the drag operation.dataObjectType:System.Windows.FormsIDataObjectThe data to drag.allowedEffectsType:System.Windows.FormsDragDropEffectsOne of theDragDropEffectsvalues.imageType:System.DrawingImageImage to show while dragging.hotSpotType:System.DrawingPointThe coordinate of the hot spot in image coordinates. 

            This is the point where the cursor will be. This point does not need to be within the image.

            For instance, if both X and Y are negative, the image will be displayed below and to the right

            of the cursor.opacityType:SystemSingleOverall opacity to use for the image. Valid values are in the range [0, 1.0], where 1.0 means totally opaque.
##### Return Value
Type:DragDropEffectsADragDropEffectsvalue that represents the final result.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DragDropHelper Class](T_Spotfire_Dxp_Forms_Components_DragDropHelper.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)