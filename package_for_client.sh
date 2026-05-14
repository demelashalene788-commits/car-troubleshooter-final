#!/bin/bash
echo "========================================="
echo "📦 Packaging Car Troubleshooter for Client"
echo "========================================="

# Create package name with date
PACKAGE_NAME="Car_Troubleshooter_$(date +%Y%m%d)"

# Create temp directory
mkdir -p /tmp/$PACKAGE_NAME

# Copy all source code
cp -r src /tmp/$PACKAGE_NAME/
cp -r models /tmp/$PACKAGE_NAME/
cp requirements.txt /tmp/$PACKAGE_NAME/
cp README.md /tmp/$PACKAGE_NAME/
cp TECHNICAL_DOCS.md /tmp/$PACKAGE_NAME/
cp USER_MANUAL.md /tmp/$PACKAGE_NAME/
cp QUICK_REFERENCE.md /tmp/$PACKAGE_NAME/
cp INSTALLATION.md /tmp/$PACKAGE_NAME/
cp CHANGELOG.md /tmp/$PACKAGE_NAME/
cp CLIENT_SUMMARY.md /tmp/$PACKAGE_NAME/
cp LICENSE /tmp/$PACKAGE_NAME/
cp launch.sh /tmp/$PACKAGE_NAME/

# Create a zip file
cd /tmp
zip -r $PACKAGE_NAME.zip $PACKAGE_NAME/

# Move to home directory
mv $PACKAGE_NAME.zip ~/

# Clean up
rm -rf /tmp/$PACKAGE_NAME

echo ""
echo "✅ Package created: ~/$PACKAGE_NAME.zip"
echo "📦 Size: $(du -h ~/$PACKAGE_NAME.zip | cut -f1)"
echo ""
echo "To send to client:"
echo "  Email: Attach $PACKAGE_NAME.zip"
echo "  Or upload to cloud storage"
